"""Inspect or initialize the required PSS layout in an approved project root."""

import argparse
import os
import stat
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile


LAYOUT = {
    "AGENTS.md": stat.S_ISREG,
    ".agents": stat.S_ISDIR,
    ".agents/skills": stat.S_ISDIR,
    ".agents/rules": stat.S_ISDIR,
    ".agents/knowledge": stat.S_ISDIR,
}
TEMPLATE = Path(__file__).resolve().parents[1] / "templates/AGENTS.md"


def inspect(root):
    statuses = {}
    for name, expected_type in LAYOUT.items():
        parent = str(Path(name).parent)
        if statuses.get(parent) in {"conflict", "blocked"}:
            statuses[name] = "blocked"
            continue
        try:
            mode = (root / name).lstat().st_mode
        except FileNotFoundError:
            statuses[name] = "missing"
        else:
            statuses[name] = "present" if expected_type(mode) else "conflict"
    return statuses


def create_entry_point(root):
    # Publish the full template atomically without replacing an existing entry.
    with NamedTemporaryFile(dir=root, prefix=".pss-agents-") as draft:
        draft.write(TEMPLATE.read_bytes())
        draft.flush()
        os.link(draft.name, root / "AGENTS.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("inspect", "initialize"))
    parser.add_argument("root", type=Path)
    args = parser.parse_args()

    try:
        root = args.root.absolute()
        if root != root.resolve(strict=True) or not root.is_dir():
            parser.error("root must be an existing directory with a canonical path")
        statuses = inspect(root)
        conflict = "conflict" in statuses.values()
        if args.action == "initialize" and not conflict:
            for name, status in statuses.items():
                if status == "missing":
                    if name == "AGENTS.md":
                        create_entry_point(root)
                    else:
                        (root / name).mkdir()
                    statuses[name] = "created"
        for name, status in statuses.items():
            print(f"{status}\t{name}")
        return int(conflict)
    except (OSError, RuntimeError) as error:
        print(f"workspace: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

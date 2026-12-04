"""Inventory, review, and scaffold Rules/Knowledge without overwriting content."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RULE_TEMPLATE = REPO / "templates/rule.md"
KNOWLEDGE_TEMPLATE = REPO / "templates/knowledge.md"
SCOPE_RE = re.compile(r"(?im)^\s*[-*]?\s*Scope:\s*(.+?)\s*$")
APPLIES_RE = re.compile(r"(?im)^\s*[-*]?\s*Applies:\s*(.+?)\s*$")
SOURCE_RE = re.compile(r"(?im)^\s*[-*]?\s*Source:\s*(.+?)\s*$")
REVIEWED_RE = re.compile(r"(?im)^\s*[-*]?\s*Reviewed:\s*(\d{4}-\d{2}-\d{2})\s*$")
HEADING_RE = re.compile(r"(?m)^#\s+(.+?)\s*$")


def resolve_root(path: Path) -> Path:
    root = path.absolute()
    if root != root.resolve(strict=True) or not root.is_dir():
        raise ValueError("root must be an existing directory with a canonical path")
    return root


def approx_tokens(text: str) -> int:
    return max(1, (len(text.encode("utf-8")) + 3) // 4) if text else 0


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def first_match(pattern: re.Pattern[str], text: str) -> str | None:
    match = pattern.search(text)
    return match.group(1).strip() if match else None


def list_markdown(directory: Path) -> list[Path]:
    if not directory.is_dir():
        return []
    return sorted(path for path in directory.iterdir() if path.is_file() and path.suffix == ".md")


def clean_field(value: str | None) -> str | None:
    if value is None:
        return None
    return value.strip().strip("`").strip() or None


def parse_rule(path: Path) -> dict:
    text = read_text(path)
    return {
        "kind": "rule",
        "path": path,
        "name": path.stem,
        "heading": first_match(HEADING_RE, text),
        "scope": clean_field(first_match(SCOPE_RE, text)),
        "applies": clean_field(first_match(APPLIES_RE, text)),
        "bytes": len(text.encode("utf-8")),
        "tokens": approx_tokens(text),
        "text": text,
    }


def parse_knowledge(path: Path) -> dict:
    text = read_text(path)
    reviewed = first_match(REVIEWED_RE, text)
    return {
        "kind": "knowledge",
        "path": path,
        "name": path.stem,
        "heading": first_match(HEADING_RE, text),
        "source": clean_field(first_match(SOURCE_RE, text)),
        "reviewed": reviewed,
        "bytes": len(text.encode("utf-8")),
        "tokens": approx_tokens(text),
        "text": text,
    }


def inventory(root: Path) -> tuple[list[dict], list[dict], list[str]]:
    notes: list[str] = []
    rules_dir = root / ".agents/rules"
    knowledge_dir = root / ".agents/knowledge"
    if not rules_dir.is_dir():
        notes.append("missing\t.agents/rules")
    if not knowledge_dir.is_dir():
        notes.append("missing\t.agents/knowledge")
    rules = []
    knowledge = []
    for path in list_markdown(rules_dir):
        try:
            rules.append(parse_rule(path))
        except OSError as error:
            notes.append(f"unreadable\t{path.relative_to(root)}\t{error}")
    for path in list_markdown(knowledge_dir):
        try:
            knowledge.append(parse_knowledge(path))
        except OSError as error:
            notes.append(f"unreadable\t{path.relative_to(root)}\t{error}")
    return rules, knowledge, notes


def normalize_scope(scope: str | None) -> str | None:
    if not scope:
        return None
    value = scope.strip().strip("`").rstrip("/")
    return value or None


def scopes_overlap(left: str, right: str) -> bool:
    if left == right:
        return True
    if left.endswith("/**"):
        prefix = left[:-3]
        return right == prefix or right.startswith(prefix + "/")
    if right.endswith("/**"):
        prefix = right[:-3]
        return left == prefix or left.startswith(prefix + "/")
    if left.endswith("/*"):
        prefix = left[:-1]
        return right.startswith(prefix) and "/" not in right[len(prefix) :]
    if right.endswith("/*"):
        prefix = right[:-1]
        return left.startswith(prefix) and "/" not in left[len(prefix) :]
    return False


def find_conflicts(rules: list[dict]) -> list[dict]:
    findings: list[dict] = []
    by_name: dict[str, list[dict]] = {}
    for rule in rules:
        by_name.setdefault(rule["name"], []).append(rule)
    for name, group in by_name.items():
        if len(group) > 1:
            findings.append(
                {
                    "status": "duplicate",
                    "name": name,
                    "paths": [str(item["path"]) for item in group],
                }
            )
    scoped = [(normalize_scope(rule["scope"]), rule) for rule in rules]
    scoped = [(scope, rule) for scope, rule in scoped if scope]
    for index, (left_scope, left) in enumerate(scoped):
        for right_scope, right in scoped[index + 1 :]:
            if left["path"] == right["path"]:
                continue
            if scopes_overlap(left_scope, right_scope):
                findings.append(
                    {
                        "status": "overlap",
                        "scopes": [left_scope, right_scope],
                        "paths": [str(left["path"]), str(right["path"])],
                    }
                )
    return findings


def freshness_status(item: dict, today: date, max_age_days: int) -> str:
    reviewed = item.get("reviewed")
    source = item.get("source")
    if not reviewed and not source:
        return "incomplete"
    if not reviewed or not source:
        return "incomplete"
    try:
        reviewed_date = datetime.strptime(reviewed, "%Y-%m-%d").date()
    except ValueError:
        return "unparsed"
    if reviewed_date > today:
        return "unparsed"
    if today - reviewed_date > timedelta(days=max_age_days):
        return "stale"
    return "fresh"


def agents_check(root: Path) -> list[str]:
    path = root / "AGENTS.md"
    if not path.is_file():
        return ["missing\tAGENTS.md"]
    text = read_text(path)
    checks = [
        (".agents/rules", "rules"),
        (".agents/knowledge", "knowledge"),
        (".agents/skills", "skills"),
    ]
    results = []
    for needle, label in checks:
        status = "present" if needle in text else "missing-ref"
        results.append(f"{status}\t{label}\t{needle}")
    return results


def skill_metadata(root: Path) -> list[dict]:
    skills_dir = root / ".agents/skills"
    items = []
    if not skills_dir.is_dir():
        return items
    for skill_dir in sorted(path for path in skills_dir.iterdir() if path.is_dir()):
        skill = skill_dir / "SKILL.md"
        if not skill.is_file():
            continue
        text = read_text(skill)
        frontmatter = ""
        if text.startswith("---"):
            end = text.find("\n---", 3)
            if end != -1:
                frontmatter = text[: end + 4]
        items.append(
            {
                "name": skill_dir.name,
                "path": skill,
                "meta_tokens": approx_tokens(frontmatter or text.splitlines()[0] if text else ""),
                "body_tokens": approx_tokens(text),
                "bytes": len(text.encode("utf-8")),
            }
        )
    return items


def context_report(root: Path, rules: list[dict], knowledge: list[dict]) -> list[str]:
    lines = []
    agents = root / "AGENTS.md"
    if agents.is_file():
        text = read_text(agents)
        lines.append(
            f"entry\tAGENTS.md\tbytes={len(text.encode('utf-8'))}\ttokens≈{approx_tokens(text)}"
        )
    rule_meta = sum(approx_tokens(f"{item['name']}:{item.get('scope') or ''}") for item in rules)
    knowledge_meta = sum(
        approx_tokens(f"{item['name']}:{item.get('source') or ''}") for item in knowledge
    )
    lines.append(f"layer\trule-metadata\tcount={len(rules)}\ttokens≈{rule_meta}")
    lines.append(f"layer\tknowledge-metadata\tcount={len(knowledge)}\ttokens≈{knowledge_meta}")
    lines.append(
        "layer\trule-bodies\tcount="
        f"{len(rules)}\ttokens≈{sum(item['tokens'] for item in rules)}"
    )
    lines.append(
        "layer\tknowledge-bodies\tcount="
        f"{len(knowledge)}\ttokens≈{sum(item['tokens'] for item in knowledge)}"
    )
    skills = skill_metadata(root)
    lines.append(
        "layer\tskill-metadata\tcount="
        f"{len(skills)}\ttokens≈{sum(item['meta_tokens'] for item in skills)}"
    )
    lines.append(
        "layer\tskill-bodies\tcount="
        f"{len(skills)}\ttokens≈{sum(item['body_tokens'] for item in skills)}"
    )
    progressive = 0
    if agents.is_file():
        progressive += approx_tokens(read_text(agents))
    progressive += rule_meta + knowledge_meta + sum(item["meta_tokens"] for item in skills)
    eager = progressive + sum(item["tokens"] for item in rules)
    eager += sum(item["tokens"] for item in knowledge)
    eager += sum(item["body_tokens"] for item in skills)
    lines.append(f"compare\tprogressive-entry+metadata\ttokens≈{progressive}")
    lines.append(f"compare\teager-all-bodies\ttokens≈{eager}")
    if eager:
        saved = max(0, eager - progressive)
        lines.append(f"compare\tpotential-save\ttokens≈{saved}\tratio≈{saved / eager:.2f}")
    return lines


def write_new_file(path: Path, template: Path, replacements: dict[str, str]) -> str:
    if path.exists():
        return "exists"
    text = template.read_text(encoding="utf-8")
    for key, value in replacements.items():
        text = text.replace(key, value)
    path.write_text(text, encoding="utf-8")
    return "created"


def cmd_inventory(root: Path) -> int:
    rules, knowledge, notes = inventory(root)
    for note in notes:
        print(note)
    for rule in rules:
        scope = rule["scope"] or "-"
        print(f"rule\t{rule['name']}\tscope={scope}\tbytes={rule['bytes']}")
    for item in knowledge:
        source = item["source"] or "-"
        reviewed = item["reviewed"] or "-"
        print(
            f"knowledge\t{item['name']}\tsource={source}\treviewed={reviewed}\tbytes={item['bytes']}"
        )
    print(f"summary\trules={len(rules)}\tknowledge={len(knowledge)}")
    return 0


def cmd_conflicts(root: Path) -> int:
    rules, _, notes = inventory(root)
    for note in notes:
        print(note)
    findings = find_conflicts(rules)
    for item in findings:
        if item["status"] == "duplicate":
            print(f"duplicate\t{item['name']}\t" + ",".join(item["paths"]))
        else:
            scopes = "|".join(item["scopes"])
            print(f"overlap\t{scopes}\t" + ",".join(item["paths"]))
    print(f"summary\tfindings={len(findings)}")
    return 1 if findings else 0


def cmd_freshness(root: Path, max_age_days: int) -> int:
    _, knowledge, notes = inventory(root)
    for note in notes:
        print(note)
    today = date.today()
    counts = {"fresh": 0, "stale": 0, "incomplete": 0, "unparsed": 0}
    for item in knowledge:
        status = freshness_status(item, today, max_age_days)
        counts[status] += 1
        reviewed = item["reviewed"] or "-"
        source = item["source"] or "-"
        print(
            f"{status}\t{item['name']}\treviewed={reviewed}\tsource={source}"
        )
    print(
        "summary\t"
        + "\t".join(f"{key}={value}" for key, value in counts.items())
    )
    return 1 if counts["stale"] or counts["incomplete"] or counts["unparsed"] else 0


def cmd_agents_check(root: Path) -> int:
    results = agents_check(root)
    missing = False
    for line in results:
        print(line)
        if line.startswith("missing") or line.startswith("missing-ref"):
            missing = True
    return 1 if missing else 0


def cmd_context(root: Path) -> int:
    rules, knowledge, notes = inventory(root)
    for note in notes:
        print(note)
    for line in context_report(root, rules, knowledge):
        print(line)
    return 0


def cmd_init(root: Path, kind: str, name: str) -> int:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        print(f"invalid-name\t{name}", file=sys.stderr)
        return 2
    directory = root / (".agents/rules" if kind == "rule" else ".agents/knowledge")
    if not directory.is_dir():
        print(f"missing\t{directory.relative_to(root)}", file=sys.stderr)
        return 1
    path = directory / f"{name}.md"
    if kind == "rule":
        status = write_new_file(
            path,
            RULE_TEMPLATE,
            {"{{name}}": name, "{{scope}}": ".", "{{applies}}": "project-wide constraints"},
        )
    else:
        status = write_new_file(
            path,
            KNOWLEDGE_TEMPLATE,
            {
                "{{name}}": name,
                "{{source}}": "local-project",
                "{{reviewed}}": date.today().isoformat(),
            },
        )
    print(f"{status}\t{path.relative_to(root)}")
    return 0 if status == "created" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action",
        choices=(
            "inventory",
            "conflicts",
            "freshness",
            "agents-check",
            "context",
            "init-rule",
            "init-knowledge",
        ),
    )
    parser.add_argument("root", type=Path)
    parser.add_argument("name", nargs="?", default=None)
    parser.add_argument("--max-age-days", type=int, default=90)
    args = parser.parse_args()
    try:
        root = resolve_root(args.root)
        if args.action == "inventory":
            return cmd_inventory(root)
        if args.action == "conflicts":
            return cmd_conflicts(root)
        if args.action == "freshness":
            return cmd_freshness(root, args.max_age_days)
        if args.action == "agents-check":
            return cmd_agents_check(root)
        if args.action == "context":
            return cmd_context(root)
        if args.action in {"init-rule", "init-knowledge"}:
            if not args.name:
                parser.error(f"{args.action} requires <name>")
            kind = "rule" if args.action == "init-rule" else "knowledge"
            return cmd_init(root, kind, args.name)
        parser.error(f"unknown action {args.action}")
        return 2
    except (OSError, ValueError, RuntimeError) as error:
        print(f"rules_knowledge: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

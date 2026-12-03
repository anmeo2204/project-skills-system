import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
RESOURCES = (".agents/skills", ".agents/rules", ".agents/knowledge")


class WorkspaceTest(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name).resolve() / "project"
        self.root.mkdir()

    def run_workspace(self, action, status=0, root=None):
        result = subprocess.run(
            [sys.executable, str(REPO / "tools/workspace.py"), action, str(root or self.root)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result.stdout

    def snapshot(self):
        return {
            str(path.relative_to(self.root)): (
                stat.S_IMODE(path.stat().st_mode),
                path.read_bytes() if path.is_file() else None,
            )
            for path in self.root.rglob("*")
        }

    def test_empty_workspace(self):
        self.assertIn("missing\tAGENTS.md", self.run_workspace("inspect"))
        self.assertEqual(self.snapshot(), {})
        self.assertIn("created\tAGENTS.md", self.run_workspace("initialize"))
        initialized = self.snapshot()
        self.assertEqual(len(initialized), 5)
        self.assertEqual(
            initialized["AGENTS.md"][1], (REPO / "templates/AGENTS.md").read_bytes()
        )
        inventory = self.run_workspace("inspect")
        for resource in RESOURCES:
            self.assertIn(f"present\t{resource}", inventory)
            self.assertIsNone(initialized[resource][1])
        self.assertEqual(self.run_workspace("initialize"), inventory)
        self.assertEqual(self.snapshot(), initialized)

    def test_partial_project_preserves_byte_content_and_modes(self):
        skill = self.root / ".agents/skills/local/SKILL.md"
        skill.parent.mkdir(parents=True)
        for path in ("AGENTS.md", "existing.txt", ".agents/skills/local/SKILL.md"):
            (self.root / path).write_bytes(b"Existing contents\r\n")
        (self.root / "AGENTS.md").chmod(0o640)
        before = self.snapshot()
        report = self.run_workspace("initialize")
        self.assertIn("present\tAGENTS.md", report)
        self.assertIn("created\t.agents/knowledge", report)
        after = self.snapshot()
        self.assertEqual(set(after) - set(before), {".agents/rules", ".agents/knowledge"})
        self.assertEqual({path: after[path] for path in before}, before)
        self.assertNotIn("created", self.run_workspace("initialize"))
        self.assertEqual(self.snapshot(), after)

    def test_conflicts_are_reported_before_writing(self):
        agents = self.root / ".agents"
        agents.write_text("keep this")
        before = self.snapshot()
        inventory = self.run_workspace("inspect", status=1)
        self.assertIn("conflict\t.agents", inventory)
        self.assertIn("blocked\t.agents/skills", inventory)
        self.assertEqual(self.run_workspace("initialize", status=1), inventory)
        self.assertEqual(self.snapshot(), before)

    def test_symlink_targets_are_preserved(self):
        outside = self.root.parent / "outside"
        outside.mkdir()
        alias = self.root.parent / "alias"
        alias.symlink_to(self.root, target_is_directory=True)
        self.run_workspace("initialize", root=alias, status=2)
        self.assertEqual(self.snapshot(), {})
        (self.root / ".agents").symlink_to(outside, target_is_directory=True)
        self.assertIn("conflict\t.agents", self.run_workspace("initialize", status=1))
        self.assertEqual(list(outside.iterdir()), [])
        self.assertFalse((self.root / "AGENTS.md").exists())


if __name__ == "__main__":
    unittest.main()

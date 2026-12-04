import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
TOOL = REPO / "tools/rules_knowledge.py"


class RulesKnowledgeTest(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name).resolve() / "project"
        self.root.mkdir()
        (self.root / ".agents/rules").mkdir(parents=True)
        (self.root / ".agents/knowledge").mkdir(parents=True)
        (self.root / ".agents/skills").mkdir(parents=True)
        (self.root / "AGENTS.md").write_text(
            "\n".join(
                [
                    "# Project",
                    "",
                    "- Use `.agents/rules/` for constraints.",
                    "- Use `.agents/knowledge/` for context.",
                    "- Use `.agents/skills/` for workflows.",
                    "",
                ]
            ),
            encoding="utf-8",
        )

    def run_tool(self, action, *extra, status=0):
        result = subprocess.run(
            [sys.executable, str(TOOL), action, str(self.root), *extra],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result.stdout

    def write(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_inventory_init_and_preservation(self):
        empty = self.run_tool("inventory")
        self.assertIn("summary\trules=0\tknowledge=0", empty)
        created = self.run_tool("init-rule", "release")
        self.assertIn("created\t.agents/rules/release.md", created)
        before = (self.root / ".agents/rules/release.md").read_bytes()
        self.assertEqual(self.run_tool("init-rule", "release", status=1).strip(), "exists\t.agents/rules/release.md")
        self.assertEqual((self.root / ".agents/rules/release.md").read_bytes(), before)
        knowledge = self.run_tool("init-knowledge", "demo")
        self.assertIn("created\t.agents/knowledge/demo.md", knowledge)
        inventory = self.run_tool("inventory")
        self.assertIn("rule\trelease\tscope=.", inventory)
        self.assertIn("knowledge\tdemo\tsource=local-project", inventory)

    def test_conflict_and_clean_scopes(self):
        self.write(
            ".agents/rules/api.md",
            "# api\n\n- Scope: `services/api/**`\n- Applies: API work\n\nRequire tests.\n",
        )
        self.write(
            ".agents/rules/web.md",
            "# web\n\n- Scope: `services/web/**`\n- Applies: Web work\n\nRequire lint.\n",
        )
        clean = self.run_tool("conflicts")
        self.assertIn("summary\tfindings=0", clean)
        self.write(
            ".agents/rules/api-extra.md",
            "# api-extra\n\n- Scope: `services/api/**`\n- Applies: Extra API work\n\nDeny force push.\n",
        )
        conflicted = self.run_tool("conflicts", status=1)
        self.assertIn("overlap\tservices/api/**|services/api/**", conflicted)
        self.assertIn("summary\tfindings=1", conflicted)

    def test_freshness_agents_check_and_context(self):
        self.write(
            ".agents/knowledge/current.md",
            "# current\n\n- Source: docs/current.md\n- Reviewed: 2026-12-01\n\nStill valid.\n",
        )
        self.write(
            ".agents/knowledge/old.md",
            "# old\n\n- Source: docs/old.md\n- Reviewed: 2020-01-01\n\nOutdated.\n",
        )
        self.write(
            ".agents/knowledge/incomplete.md",
            "# incomplete\n\nMissing metadata.\n",
        )
        freshness = self.run_tool("freshness", status=1)
        self.assertIn("fresh\tcurrent\treviewed=2026-12-01", freshness)
        self.assertIn("stale\told\treviewed=2020-01-01", freshness)
        self.assertIn("incomplete\tincomplete", freshness)
        self.assertIn("present\trules\t.agents/rules", self.run_tool("agents-check"))
        (self.root / "AGENTS.md").write_text("# bare\n", encoding="utf-8")
        missing = self.run_tool("agents-check", status=1)
        self.assertIn("missing-ref\trules\t.agents/rules", missing)
        self.write(
            ".agents/skills/demo/SKILL.md",
            "---\nname: demo\ndescription: Demo skill\n---\n\nBody details.\n",
        )
        context = self.run_tool("context")
        self.assertIn("compare\tprogressive-entry+metadata", context)
        self.assertIn("compare\teager-all-bodies", context)
        self.assertIn("compare\tpotential-save", context)


if __name__ == "__main__":
    unittest.main()

"""Minimal Skills CLI install/remove smoke on an isolated fixture."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
SOURCE_SKILL = REPO / ".agents/skills/manage-project-skills"


class SkillLifecycleSmokeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if shutil.which("npx") is None:
            raise unittest.SkipTest("npx not available")
        if not SOURCE_SKILL.is_dir():
            raise unittest.SkipTest("manage-project-skills source missing")

    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        base = Path(fixture.name).resolve()
        self.home = base / "home"
        self.home.mkdir()
        self.npm_cache = base / "npm-cache"
        self.npm_cache.mkdir()
        self.xdg_cache = base / "xdg-cache"
        self.xdg_config = base / "xdg-config"
        self.xdg_data = base / "xdg-data"
        self.xdg_cache.mkdir()
        self.xdg_config.mkdir()
        self.xdg_data.mkdir()
        self.root = base / "project"
        self.root.mkdir()
        self.source = base / "skill-source"
        self.source.mkdir()
        shutil.copytree(SOURCE_SKILL, self.source / "manage-project-skills")
        subprocess.run(
            [sys.executable, str(REPO / "tools/workspace.py"), "initialize", str(self.root)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.env = os.environ.copy()
        self.env.update(
            {
                "HOME": str(self.home),
                "npm_config_cache": str(self.npm_cache),
                "NPM_CONFIG_CACHE": str(self.npm_cache),
                "XDG_CACHE_HOME": str(self.xdg_cache),
                "XDG_CONFIG_HOME": str(self.xdg_config),
                "XDG_DATA_HOME": str(self.xdg_data),
                # Keep agent detection local to fixture home
                "CURSOR_CONFIG_DIR": str(self.home / ".cursor"),
            }
        )
        (self.home / ".cursor").mkdir()

    def run_skills(self, *args):
        return subprocess.run(
            ["npx", "--yes", "skills@1.10.0", *args],
            cwd=self.root,
            env=self.env,
            capture_output=True,
            text=True,
        )

    def test_skills_cli_add_and_remove_project_skill(self):
        add = self.run_skills(
            "add",
            str(self.source),
            "--skill",
            "manage-project-skills",
            "--agent",
            "cursor",
            "--yes",
        )
        self.assertEqual(add.returncode, 0, add.stdout + add.stderr)
        installed = self.root / ".agents/skills/manage-project-skills/SKILL.md"
        self.assertTrue(installed.is_file())
        for reference in ("capability-assessment.md", "discovery-review.md"):
            with self.subTest(reference=reference):
                relative = Path("references") / reference
                self.assertEqual(
                    (installed.parent / relative).read_bytes(),
                    (SOURCE_SKILL / relative).read_bytes(),
                )
        # Skills under isolated HOME should not appear as production user skills
        self.assertFalse((Path.home() / ".cursor/skills/manage-project-skills").exists())
        remove = self.run_skills("remove", "manage-project-skills", "--yes")
        self.assertEqual(remove.returncode, 0, remove.stdout + remove.stderr)
        self.assertFalse((self.root / ".agents/skills/manage-project-skills").exists())


if __name__ == "__main__":
    unittest.main()

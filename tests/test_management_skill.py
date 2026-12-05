"""Static checks for the portable Management Skill package."""

import re
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / ".agents/skills/manage-project-skills"


class ManagementSkillTest(unittest.TestCase):
    def test_entry_point_metadata(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        frontmatter = re.match(r"\A---\n(.+?)\n---\n", entry, re.DOTALL)
        self.assertIsNotNone(frontmatter)
        self.assertIn(f"name: {SKILL.name}", frontmatter[1].splitlines())
        description = re.search(r"^description: (.+)$", frontmatter[1], re.MULTILINE)
        self.assertIsNotNone(description)
        self.assertLessEqual(len(description[1]), 1024)

    def test_progressive_references_are_packaged(self):
        entry = SKILL / "SKILL.md"
        documents = [entry, *sorted((SKILL / "references").glob("*.md"))]
        entry_links = re.findall(r"\]\(([^)]+)\)", entry.read_text(encoding="utf-8"))
        for name in ("capability-assessment.md", "discovery-review.md"):
            self.assertIn(f"references/{name}", entry_links)
        for document in documents:
            for link in re.findall(r"\]\(([^)]+)\)", document.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                with self.subTest(document=document.name, link=link):
                    target = (document.parent / link.partition("#")[0]).resolve()
                    self.assertTrue(target.is_relative_to(SKILL))
                    self.assertTrue(target.is_file())

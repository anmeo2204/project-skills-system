"""Static checks for the portable Management Skill package."""

import re
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / ".agents/skills/manage-project-skills"
ENTRY = SKILL / "SKILL.md"
CAPABILITY = SKILL / "references/capability-assessment.md"
DISCOVERY = SKILL / "references/discovery-review.md"


class ManagementSkillTest(unittest.TestCase):
    def test_entry_point_metadata(self):
        entry = ENTRY.read_text(encoding="utf-8")
        frontmatter = re.match(r"\A---\n(.+?)\n---\n", entry, re.DOTALL)
        self.assertIsNotNone(frontmatter)
        self.assertIn(f"name: {SKILL.name}", frontmatter[1].splitlines())
        description = re.search(r"^description: (.+)$", frontmatter[1], re.MULTILINE)
        self.assertIsNotNone(description)
        self.assertLessEqual(len(description[1]), 1024)
        self.assertRegex(description[1], r"technology-driven|Technology-driven")

    def test_progressive_references_are_packaged(self):
        documents = [ENTRY, *sorted((SKILL / "references").glob("*.md"))]
        entry_links = re.findall(r"\]\(([^)]+)\)", ENTRY.read_text(encoding="utf-8"))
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

    def test_technology_driven_discovery_contract(self):
        entry = ENTRY.read_text(encoding="utf-8")
        capability = CAPABILITY.read_text(encoding="utf-8")
        discovery = DISCOVERY.read_text(encoding="utf-8")

        self.assertIn("Gap-driven", entry)
        self.assertIn("Technology-driven", entry)
        self.assertIn("manifest", entry.lower())
        self.assertIn("lockfile", entry.lower())
        self.assertIn("khoảng trống đáng xét Skill ngoài hoặc khi khảo sát theo công nghệ", entry)

        self.assertIn("Nhận diện công nghệ", capability)
        for token in ("package.json", "go.mod", "composer.json", "package-lock.json"):
            self.assertIn(token, capability)
        self.assertIn("không tự động kết thúc", capability.lower())
        self.assertIn("initial setup", capability.lower())
        self.assertIn("maintenance", capability.lower())
        self.assertIn("không giả định đã khảo sát", capability.lower())

        self.assertIn("Technology-driven", discovery)
        self.assertIn("Gap-driven", discovery)
        for decision in (
            "Install",
            "Improve Existing",
            "Keep Existing",
            "Reject",
            "Defer",
        ):
            self.assertIn(decision, discovery)
        discovery_lower = discovery.lower()
        for token in (
            "skills.sh",
            "Official Skills",
            "compatibility",
            "giá trị bổ sung",
            "fixture",
            "template",
            "công nghệ đã nhận diện",
            "công nghệ đã khảo sát",
            "công nghệ chưa khảo sát",
            "phê duyệt",
        ):
            with self.subTest(token=token):
                self.assertIn(token.lower(), discovery_lower)

        combined = entry + capability + discovery
        self.assertIn("Không xây persistent state, database, cache engine, provider adapter hay catalog riêng", discovery)
        self.assertNotIn("PSS Manager", combined)
        self.assertNotRegex(combined, r"(?i)\b(create|thêm|xây dựng)\b.{0,40}\b(discovery engine|skills database)\b")

    def test_explicit_approval_two_phase_contract(self):
        entry = ENTRY.read_text(encoding="utf-8")
        capability = CAPABILITY.read_text(encoding="utf-8")
        discovery = DISCOVERY.read_text(encoding="utf-8")
        entry_lower = entry.lower()

        self.assertIn("Pha 1", entry)
        self.assertIn("Pha 2", entry)
        self.assertIn("create-skill", entry)
        self.assertIn("cứ thêm skill phù hợp", entry_lower)
        self.assertIn("lượt tiếp theo", entry_lower)
        self.assertIn("materialize", entry_lower)
        self.assertIn("canonical", entry_lower)
        self.assertRegex(entry_lower, r"không.{0,40}phê duyệt")
        self.assertRegex(entry_lower, r"sau.{0,10}phê duyệt")
        self.assertRegex(entry_lower, r"không mở hoặc theo `?create-skill`?")

        self.assertIn("materialize", capability.lower())
        self.assertIn("create-skill", discovery.lower())
        self.assertIn("sandbox không thay thế phê duyệt", discovery.lower())
        self.assertIn("cứ thêm skill", capability.lower())


if __name__ == "__main__":
    unittest.main()

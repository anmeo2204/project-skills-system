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

    def test_required_sections(self):
        # Check structure, not wording, so prose edits do not break the suite.
        required = {
            ENTRY: ("Pha 1", "Pha 2"),
            CAPABILITY: ("Nhận diện công nghệ", "Trạng thái và quyết định", "Bàn giao"),
            DISCOVERY: ("Khi nào mở", "Tra cứu", "Review tĩnh", "Quyết định đề xuất", "Nội dung báo cáo"),
        }
        for document, prefixes in required.items():
            headings = re.findall(r"^##\s+(.+)$", document.read_text(encoding="utf-8"), re.MULTILINE)
            for prefix in prefixes:
                with self.subTest(document=document.name, section=prefix):
                    self.assertTrue(any(h.startswith(prefix) for h in headings))

    def test_decision_vocabulary(self):
        discovery = DISCOVERY.read_text(encoding="utf-8")
        for decision in ("Install", "Improve Existing", "Keep Existing", "Reject", "Defer"):
            with self.subTest(decision=decision):
                self.assertIn(f"**{decision}**", discovery)

    def test_approval_gate_markers(self):
        # Phase 1 must stay read-only for skills; these identifiers are the gate's anchors.
        entry = ENTRY.read_text(encoding="utf-8")
        for token in ("create-skill", ".agents/skills/", "Phê duyệt"):
            with self.subTest(token=token):
                self.assertIn(token, entry)

    def test_package_is_self_contained(self):
        combined = "".join(d.read_text(encoding="utf-8") for d in (ENTRY, CAPABILITY, DISCOVERY))
        self.assertNotIn("PSS Manager", combined)

    def test_tool_scan_procedure(self):
        text = CAPABILITY.read_text(encoding="utf-8")
        section = re.search(r"^## Nhận diện công nghệ.*?(?=^## )", text, re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(section)
        section = section[0]
        subsections = re.findall(r"^###\s+(.+)$", section, re.MULTILINE)
        self.assertIn("Công nghệ", subsections)
        self.assertTrue(any(s.startswith("Công cụ và skill ngoài") for s in subsections))
        # Signal sources, read-only boundary and approval hand-off are the procedure's anchors.
        tokens = {
            "signals": (".kiro/", ".cursor/", ".claude/", "~/.agents/skills", ".git/info/exclude", ".gitignore", "*-out/"),
            "read_only": ("chỉ đọc", "command -v", "--help", "không ghi tệp"),
            "labels": ("**đã xác minh**", "**giả thuyết**", "**chưa xác minh**"),
            "approval": ("](discovery-review.md)", "](#bàn-giao)", "phê duyệt"),
            # Anchors added from the phase 2 field trial on two real projects.
            "phase2": ("cầu nối", "`rules/`", "mà `AGENTS.md` dẫn tới", "symlink hỏng", "dấu vết cũ", "metadata", "`.env`"),
            "stale_trace": ("công cụ cụ thể", "mẫu mặc định", "mọi cấp thư mục"),
        }
        for group, values in tokens.items():
            for token in values:
                with self.subTest(group=group, token=token):
                    self.assertIn(token, section)


if __name__ == "__main__":
    unittest.main()

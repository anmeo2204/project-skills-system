# Project Skills System (PSS)

PSS là bộ quy ước và công cụ để Codex, Cursor, Kiro và Antigravity dùng chung Skills, Rules và Knowledge của một project. Mọi tài nguyên nằm trong `.agents/`, với `AGENTS.md` làm điểm vào.

```text
my-project/
├── AGENTS.md
└── .agents/
    ├── skills/
    ├── rules/
    └── knowledge/
```

## Quick Start

```sh
python3 tools/workspace.py inspect /path/to/my-project
python3 tools/workspace.py initialize /path/to/my-project
```

`initialize` chỉ tạo phần còn thiếu và không ghi đè tệp có sẵn. Chi tiết: [Quy trình hoạt động](docs/workflow.md) · [Hướng dẫn sử dụng](docs/user-guide.md#quick-start) · [Workspace Contract](docs/workspace.md) · [Cài đặt theo Provider](docs/provider-setup.md).

## Thành phần

- [Management Skill](.agents/skills/manage-project-skills/SKILL.md): đánh giá độ bao phủ và đề xuất Skills, chỉ ghi sau khi người dùng duyệt.
- [Rules & Knowledge](docs/rules-knowledge.md): kiểm kê, phát hiện chồng lấn, kiểm tra độ mới (`tools/rules_knowledge.py`).
- [Vòng đời Skills](docs/skill-lifecycle.md): cài, cập nhật, gỡ Skill cấp project.

## Trạng thái

Bản mới nhất: [v1.0.2](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.2) ([release notes](docs/release-notes-v1.0.2.md)). Dự án ở chế độ bảo trì theo [Maintenance Policy](docs/maintenance.md). Tài liệu thiết kế: [kiến trúc](docs/architecture.md), [quyết định](docs/decisions.md), [mô hình bảo mật](docs/security-model.md).

## Giấy phép

[MIT License](LICENSE). Tài liệu bên thứ ba giữ giấy phép tương ứng ([audit](docs/reports/license-portability-audit.md)).

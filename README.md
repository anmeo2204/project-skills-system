# Project Skills System (PSS)

PSS thiết kế một AI Workspace dùng chung cho Codex, Cursor, Kiro và Antigravity. Tài nguyên thuộc project được quản lý tại `.agents/`. Mỗi agent tiếp cận tài nguyên qua cơ chế native đã được xác minh cho agent đó. Paseo là một lựa chọn điều phối quá trình phát triển PSS.

**PSS v1.0.2** đã phát hành. Dự án ở **Maintenance Mode**. [Quick Start](docs/user-guide.md#quick-start) · [Maintenance Policy](docs/maintenance.md) · [Release notes v1.0.2](docs/release-notes-v1.0.2.md) · [Closure v1.0.2](docs/reports/R-release-v1.0.2-closure.md)

```text
my-project/
├── AGENTS.md
└── .agents/
    ├── skills/
    ├── rules/
    └── knowledge/
```

Xem [Workspace Contract](docs/workspace.md) để khởi tạo hoặc kiểm tra cấu trúc trong project áp dụng PSS.

- Dùng [Management Skill](.agents/skills/manage-project-skills/SKILL.md) để kiểm kê và đề xuất Skills. Khung đánh giá: [capability-assessment](.agents/skills/manage-project-skills/references/capability-assessment.md). Xem [báo cáo mẫu](docs/reports/M2-recommendation-examples.md) để đối chiếu cách đánh giá.
- Dùng [quy trình vòng đời Skills](docs/skill-lifecycle.md) cho thay đổi cấp project đã được duyệt.
- Dùng [Rules & Knowledge](docs/rules-knowledge.md) để kiểm kê Rules/Knowledge, phát hiện chồng lấn, kiểm tra độ mới, bảo trì `AGENTS.md` và ước lượng ngữ cảnh.
- Đọc [Hướng dẫn sử dụng](docs/user-guide.md) và [cài đặt theo Provider](docs/provider-setup.md).
- Đọc [AGENTS.md](AGENTS.md) để bắt đầu một lượt làm việc.
- Xem tiến độ và task được phép thực hiện trong [STATE.md](docs/STATE.md). Lượt chạy theo lịch tuân thủ [SCHEDULE.md](docs/SCHEDULE.md).
- Đọc [yêu cầu](docs/requirements.md), [kiến trúc](docs/architecture.md), [nhật ký quyết định](docs/decisions.md), [mô hình bảo mật](docs/security-model.md) và [roadmap](docs/roadmap.md).
- `v1.0.0` · [GitHub Release](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.0) · [Release notes](docs/release-notes-v1.0.0.md)
- `v1.0.1` · [GitHub Release](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.1) · ứng viên Skill `7363e23` · R2.3 **CONDITIONAL GO** đã được chấp nhận.
- `v1.0.2` · [GitHub Release](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.2) · ứng viên Skill `7ef400e` · Technology-driven Discovery + later-turn approval gate; Final Release Review **CONDITIONAL GO** đã remediate. Soft Policy limits giữ nguyên. L1–L9 và G23-CRED/G23-GHCACHE deferred giữ nguyên ([PSS-19](docs/decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred) · [PSS-25](docs/decisions.md#pss-25--release-authorization-v102)).

## Giấy phép

PSS sử dụng [MIT License](LICENSE). Tài liệu của bên thứ ba giữ thông báo và giấy phép tương ứng. [License and Portability Audit](docs/reports/license-portability-audit.md)

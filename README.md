# Project Skills System (PSS)

PSS thiết kế một AI Workspace dùng chung cho Codex, Cursor, Kiro và Antigravity. Tài nguyên thuộc project được quản lý tại `.agents/`. Mỗi agent tiếp cận tài nguyên qua cơ chế native đã được xác minh cho agent đó. Paseo là một lựa chọn điều phối quá trình phát triển PSS.

**PSS v1.0.0** đã phát hành và dự án đang ở **Maintenance Mode**. [Quick Start](docs/user-guide.md#quick-start) · [Maintenance Policy](docs/maintenance.md) · [Final Closure Report](docs/reports/A5-final-closure.md)

```text
my-project/
├── AGENTS.md
└── .agents/
    ├── skills/
    ├── rules/
    └── knowledge/
```

Xem [Workspace Contract](docs/workspace.md) để khởi tạo hoặc kiểm tra cấu trúc trong project áp dụng PSS.

- Dùng [Management Skill](.agents/skills/manage-project-skills/SKILL.md) để kiểm kê và đề xuất Skills. Xem [báo cáo mẫu](docs/reports/M2-recommendation-examples.md) để đối chiếu cách đánh giá.
- Dùng [quy trình vòng đời Skills](docs/skill-lifecycle.md) cho thay đổi cấp project đã được duyệt.
- Dùng [Rules & Knowledge](docs/rules-knowledge.md) để kiểm kê Rules/Knowledge, phát hiện chồng lấn, kiểm tra độ mới, bảo trì `AGENTS.md` và ước lượng ngữ cảnh.
- Đọc [Hướng dẫn sử dụng](docs/user-guide.md) và [cài đặt theo Provider](docs/provider-setup.md).
- Đọc [AGENTS.md](AGENTS.md) để bắt đầu một lượt làm việc.
- Xem tiến độ và task được phép thực hiện trong [STATE.md](docs/STATE.md). Lượt chạy theo lịch tuân thủ [SCHEDULE.md](docs/SCHEDULE.md).
- Đọc [yêu cầu](docs/requirements.md), [kiến trúc](docs/architecture.md), [nhật ký quyết định](docs/decisions.md), [mô hình bảo mật](docs/security-model.md) và [roadmap](docs/roadmap.md).
- UAT-01: [Closure GO](docs/reports/UAT-01-closure.md). Real Project Pilot onboarding PASS; UAT-03/UAT-04 recorded on the pilot project. Báo cáo nền: [Release Readiness Verification](docs/reports/release-readiness-verification.md) và [UAT-05](docs/reports/UAT-05-final-acceptance.md) (CONDITIONAL GO).
- M0–M6 và các phase UAT áp dụng đã hoàn tất. Technical Acceptance **CONDITIONAL GO**, L1–L9 **ACCEPTED**. G23-HIST đã xử lý trong lịch sử Git reachable. Release Candidate được chấp nhận ([PSS-19](docs/decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred)), giữ MIT. G23-CRED và G23-GHCACHE là **OPEN / DEFERRED SECURITY RISKS**, chưa khắc phục và không chặn phát hành. Release Authorization **GRANTED** ([PSS-20](docs/decisions.md#pss-20--release-authorization-v100-và-chuyển-sang-a4)) và `v1.0.0` **đã phát hành**: [GitHub Release](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.0). [Release gates](docs/reports/FINAL-acceptance.md#release-gates) · [A3 Release Preflight](docs/reports/FINAL-acceptance.md#a3-release-preflight) · [Release notes](docs/release-notes-v1.0.0.md)

## Giấy phép

PSS sử dụng [MIT License](LICENSE). Tài liệu của bên thứ ba giữ thông báo và giấy phép tương ứng. [License and Portability Audit](docs/reports/license-portability-audit.md)

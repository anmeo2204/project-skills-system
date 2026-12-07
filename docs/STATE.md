# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Maintenance Mode |
| Current task | Không có task đang mở |
| Development mode | Maintenance Mode |
| Approved scope | Không có task bảo trì đang mở. |
| Gates | Core `v1.0.2` **PUBLISHED** · PSS Manager pin `v1.0.2` **UPDATED** · Global Skill production **matches v1.0.2** |
| Status | COMPLETED |
| Next action | Chờ phạm vi bảo trì mới hoặc regression/bug mới có bằng chứng. |
| Stop boundary | Không tự mở task bảo trì khi chưa có yêu cầu mới. |
| Git Authorization | Không có quyền ghi đang mở ngoài lượt ghi nhận này. Không commit/push trừ khi người dùng cấp quyền riêng. |
| Last updated | 2026-12-07 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, A1–A5, Core `v1.0.0`/`v1.0.1`/`v1.0.2` published.
- T3–T4.3 verification chain for `v1.0.2`.
- Final Release Review **CONDITIONAL GO** + remediation **COMPLETE**.
- PSS Manager pin updated to Core `v1.0.2` @ `d9fdb68`.
- Plugin reload + Global Update production `v1.0.1` → `v1.0.2` hoàn tất; checksum khớp pin.
- Rút gọn bảo trì 2026-12-06 (người dùng duyệt): rút `AGENTS.md` và rule `development` về Maintenance Mode; rút README; gỡ `docs/reports/evidence/` khỏi `main` (220 tệp, giữ nguyên tại tag `v1.0.2`, link trong reports trỏ về tag); đổi test Management Skill sang kiểm tra cấu trúc (14 tests OK); gỡ các mục rủi ro bảo mật của pilot khỏi tài liệu (không thuộc PSS), xóa báo cáo UAT-05B/UAT-05C (vẫn có tại tag `v1.0.2`).
- Kiểm lại L1 ngày 2026-12-06 (`kiro-cli 3.8.2`, macOS, fixture `/tmp` có skill `pss-l1-probe` dưới `.agents/skills/`, client ACP tự viết gửi `initialize` + `session/new`): `kiro-cli acp --trust-tools=` chỉ advertise `graphify`, skill probe **ABSENT**; `kiro-cli acp --agent-engine=v3` advertise 31 commands gồm `pss-l1-probe`. L1 giữ nguyên. [Provider setup](provider-setup.md#kiro)
- 2026-12-06: Paseo production Kiro chuyển sang `kiro-cli acp --agent-engine v3`; discovery `.agents` qua Paseo **PASS** (agent mới), MCP HTTP có header qua ACP V3 **PASS** (probe). L1 về discovery Kiro qua Paseo được khắc phục; card Worklane thật chưa kiểm. [Provider setup](provider-setup.md#kiro)
- 2026-12-07: Chẩn đoán Cursor Project Skills native discovery trên `golang-core` + fixture — root cause frontmatter `paths:`; unscoped vẫn PRESENT; cập nhật report/provider-setup/user-guide/workspace/compatibility-backlog. Không mapping `.cursor/skills`. [Report](reports/cursor-project-skills-paths-discovery.md)

## Pending tasks

- Không có.

## Verification evidence

- [Release notes v1.0.2](release-notes-v1.0.2.md)
- [Release closure](reports/R-release-v1.0.2-closure.md)
- [Manager R5 pin update](https://github.com/anmeo2204/paseo-pss-manager/blob/main/docs/reports/R5-core-v1.0.2-pin-update.md)
- [Manager R5.1 Global Update](https://github.com/anmeo2204/paseo-pss-manager/blob/main/docs/reports/R5.1-global-update-v1.0.2.md)
- [Cursor paths discovery 2026-12-07](reports/cursor-project-skills-paths-discovery.md)

## Cổng còn mở và giới hạn đã chấp nhận

- Soft approval gate phụ thuộc model; chưa hard-enforce filesystem.
- L1–L9 và compatibility deferred giữ nguyên theo nghiệm thu trước.
- Cursor path-scoped Project Skills không vào `<agent_skills>` trên CLI/ACP đã đo (2026-12-07) — documented limitation; G06 unscoped giữ PASS.

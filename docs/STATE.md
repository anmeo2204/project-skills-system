# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | Extended shared-path verification PASS/PARTIAL — chờ duyệt mở UAT-03 |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | Preflight CONDITIONAL GO. Workspace Onboarding ACCEPTED. Shared Global Management Skill đã cài. Extended verification Kiro/Antigravity đã chạy theo phê duyệt người dùng. |
| Gates | UAT-01 GO · UAT-02 Workspace Onboarding PASS · Global Management Skill PASS · Extended Kiro/Antigravity native PASS · Paseo PARTIAL · UAT-03 AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [Extended Verification](reports/global-management-skill-extended-verification.md) và duyệt mở UAT-03 (CONDITIONAL GO: native bốn Agent đủ; Paseo skill-turn còn mở nếu bắt buộc). |
| Stop boundary | Sau Extended Shared Global Runtime Verification. Chưa mở UAT-03/UAT-04 và chưa phát hành v1.0.0. |
| Git Authorization | Commit và push báo cáo cùng evidence đã sanitize lên PSS `main`. Không commit/push golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01 (G05/G06 RESOLVED, cleanup, regression 8/8, closure GO).

- Real Project Pilot Preflight và Workspace Onboarding trên golang-core baseline `05bbcc6`, onboarding commit `938dcab`.

- Shared Global Management Skill Installation tại `~/.agents/skills/manage-project-skills/` từ pin `18aaeed`; Codex và Cursor native discovery/loading/reuse PASS. Bản cài được giữ lại.

- Extended verification: Kiro 3.8.2 và Antigravity CLI native shared-path discovery/selection/loading/inventory/reuse PASS; progressive loading PASS; không provider copy. Paseo diagnostic Ready nhưng daemon cô lập bị `EADDRINUSE :6767`.

## Pending tasks

- Duyệt mở UAT-03 Skill Management (CONDITIONAL GO).
- Paseo skill-turn cô lập (tùy điều kiện pilot) — chưa bắt buộc nếu UAT-03 chỉ dùng CLI native.
- UAT-04 Development Task chờ phê duyệt phạm vi tương ứng.
- Final Acceptance / phát hành v1.0.0 — chưa được phép.

## Verification evidence

- [Extended Global Management Skill Verification](reports/global-management-skill-extended-verification.md)
- Evidence: `docs/reports/evidence/global-mgmt-skill-extended/`
- [Global Management Skill Installation](reports/global-management-skill-installation.md)
- Evidence: `docs/reports/evidence/global-mgmt-skill/`
- [Real Project Pilot Preflight](reports/real-project-pilot-preflight.md)
- [Baseline, onboarding, preservation và idempotency](reports/real-project-pilot-onboarding.md)
- [UAT-01 Closure](reports/UAT-01-closure.md)
- Regression: 8/8 PASS

## Blockers

- Paseo end-to-end skill turn trên shared path chưa đo trong daemon cô lập (port 6767 đang dùng bởi daemon production). Không dừng daemon production trong lượt này.
- UAT-03 chờ phê duyệt phạm vi riêng.
- v1.0.0 chờ Final Acceptance sau Real Project Pilot.

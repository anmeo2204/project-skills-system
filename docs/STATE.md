# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | Kiro Runtime Discovery Investigation — chờ review trước khi đo ACP / mở UAT-03 |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | Preflight CONDITIONAL GO. Workspace Onboarding ACCEPTED. Shared Global Management Skill đã cài. Extended verification Kiro/Antigravity đã chạy. Investigation Kiro CLI vs Paseo ACP (read-only) đã ghi. |
| Gates | UAT-01 GO · UAT-02 Workspace Onboarding PASS · Global Management Skill PASS · Extended Kiro/Antigravity native PASS · Paseo Kiro Discovery `.agents` NO-GO/PARTIAL · UAT-03 AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [Kiro Runtime Discovery Investigation](reports/kiro-runtime-discovery-investigation.md); chọn đo ACP `± --agent-engine v3` hoặc chấp nhận limitation và mở UAT-03 trên CLI native. |
| Stop boundary | Sau báo cáo investigation. Không triển khai giải pháp, không mở UAT-03/UAT-04, không phát hành v1.0.0. |
| Git Authorization | Commit và push báo cáo investigation lên PSS `main`. Không commit/push golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01 (G05/G06 RESOLVED, cleanup, regression 8/8, closure GO).

- Real Project Pilot Preflight và Workspace Onboarding trên golang-core baseline `05bbcc6`, onboarding commit `938dcab`.

- Shared Global Management Skill Installation tại `~/.agents/skills/manage-project-skills/` từ pin `18aaeed`; Codex và Cursor native discovery/loading/reuse PASS. Bản cài được giữ lại.

- Extended verification: Kiro 3.8.2 và Antigravity CLI native shared-path discovery/selection/loading/inventory/reuse PASS; progressive loading PASS; không provider copy. Paseo diagnostic Ready nhưng daemon cô lập bị `EADDRINUSE :6767`.

## Pending tasks

- Review [Kiro Runtime Discovery Investigation](reports/kiro-runtime-discovery-investigation.md); duyệt follow-up ACP hoặc limitation.
- Duyệt mở UAT-03 Skill Management (CONDITIONAL GO — ưu tiên CLI native nếu Paseo Kiro vẫn PARTIAL).
- Paseo skill-turn / ACP `.agents` catalog — chưa xác minh đủ.
- UAT-04 Development Task chờ phê duyệt phạm vi tương ứng.
- Final Acceptance / phát hành v1.0.0 — chưa được phép.

## Verification evidence

- [Kiro Runtime Discovery Investigation](reports/kiro-runtime-discovery-investigation.md)
- [Extended Global Management Skill Verification](reports/global-management-skill-extended-verification.md)
- Evidence: `docs/reports/evidence/global-mgmt-skill-extended/`
- [Global Management Skill Installation](reports/global-management-skill-installation.md)
- Evidence: `docs/reports/evidence/global-mgmt-skill/`
- [Real Project Pilot Preflight](reports/real-project-pilot-preflight.md)
- [Baseline, onboarding, preservation và idempotency](reports/real-project-pilot-onboarding.md)
- [UAT-01 Closure](reports/UAT-01-closure.md)
- Regression: 8/8 PASS

## Blockers

- Paseo Kiro Discovery trên `~/.agents/skills` / project `.agents/skills` **NO-GO** cho parity (xem investigation). Daemon production vẫn chiếm `:6767`.
- UAT-03 chờ phê duyệt phạm vi riêng.
- v1.0.0 chờ Final Acceptance sau Real Project Pilot.

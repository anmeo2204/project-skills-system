# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | Global Management Skill PASS — chờ duyệt mở UAT-03 |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | Preflight CONDITIONAL GO. Workspace Onboarding ACCEPTED. Shared Global Management Skill Installation và native discovery đã được người dùng duyệt và hoàn tất. |
| Gates | UAT-01 GO · UAT-02 Workspace Onboarding PASS · Global Management Skill PASS · UAT-03 AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng duyệt mở UAT-03 Skill Management trên golang-core `938dcab` với Management Skill tại `~/.agents/skills/manage-project-skills/`. |
| Stop boundary | Sau Shared Global Runtime Verification. Chưa mở UAT-03/UAT-04 và chưa phát hành v1.0.0. |
| Git Authorization | Commit và push báo cáo, evidence đã sanitize và governance lên PSS `main`. Không commit/push golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01 (G05/G06 RESOLVED, cleanup, regression 8/8, closure GO).

- Real Project Pilot Preflight và Workspace Onboarding trên golang-core baseline `05bbcc6`, onboarding commit `938dcab`.

- Shared Global Management Skill Installation tại `~/.agents/skills/manage-project-skills/` từ pin `18aaeed`, checksum đã xác minh; Codex và Cursor native discovery/loading/reuse PASS. Bản cài được giữ lại.

## Pending tasks

- Duyệt mở UAT-03 Skill Management.
- UAT-04 Development Task chờ phê duyệt phạm vi tương ứng.
- Final Acceptance / phát hành v1.0.0 — chưa được phép.

## Verification evidence

- [Global Management Skill Installation](reports/global-management-skill-installation.md)
- Evidence: `docs/reports/evidence/global-mgmt-skill/`
- [Real Project Pilot Preflight](reports/real-project-pilot-preflight.md)
- [Baseline, onboarding, preservation và idempotency](reports/real-project-pilot-onboarding.md)
- [UAT-01 Closure](reports/UAT-01-closure.md)
- [Step 3 Cleanup](reports/UAT-01-g05-alt3-step3-cleanup.md)
- [Step 2](reports/UAT-01-g05-alt3-step2.md) · evidence `docs/reports/evidence/g05-alt3-step2/`
- Regression: 8/8 PASS

## Blockers

- Không còn blocker kỹ thuật cho shared global path trên Codex CLI `0.173.0` và Cursor Agent `2026.12.02-8b70b6c`.
- UAT-03 chờ phê duyệt phạm vi riêng.
- v1.0.0 chờ Final Acceptance sau Real Project Pilot.

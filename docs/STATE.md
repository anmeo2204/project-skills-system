# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | golang-core — Onboarding PASS, chờ duyệt shared Global Management Skill |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | Preflight CONDITIONAL GO. Đã duyệt xác minh baseline, tạo ba vị trí workspace và cập nhật báo cáo/governance PSS. |
| Gates | UAT-01 GO · UAT-02 Workspace Onboarding PASS · Global Management Skill AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [Onboarding Report](reports/real-project-pilot-onboarding.md) và duyệt riêng global install cùng phép thử native discovery. |
| Stop boundary | Sau Workspace Onboarding. Chưa ghi global, chưa chạy UAT-03/UAT-04 và chưa phát hành v1.0.0. |
| Git Authorization | Commit và push báo cáo cùng governance của pilot lên PSS `main`. Không commit/push golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01 (G05/G06 RESOLVED, cleanup, regression 8/8, closure GO).

- Real Project Pilot Preflight và Workspace Onboarding trên golang-core `05bbcc6`.

## Pending tasks

- Duyệt shared Global Management Skill và phép thử discovery.
- UAT-03 và UAT-04 chờ phê duyệt phạm vi tương ứng.
- Final Acceptance / phát hành v1.0.0 — chưa được phép.

## Verification evidence

- [Real Project Pilot Preflight](reports/real-project-pilot-preflight.md)
- [Baseline, onboarding, preservation và idempotency](reports/real-project-pilot-onboarding.md)
- [UAT-01 Closure](reports/UAT-01-closure.md)
- [Step 3 Cleanup](reports/UAT-01-g05-alt3-step3-cleanup.md)
- [Step 2](reports/UAT-01-g05-alt3-step2.md) · evidence `docs/reports/evidence/g05-alt3-step2/`
- Regression: 8/8 PASS

## Blockers

- Workspace Onboarding PASS. Cursor CLI native discovery tại shared user path chưa đo. Chờ quyền ghi global và chạy phép thử đã nêu.
- v1.0.0 chờ Final Acceptance sau Real Project Pilot.

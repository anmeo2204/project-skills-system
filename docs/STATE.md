# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot / Final Acceptance |
| Current task | UAT-05C production history remediation complete — AWAITING FINAL ACCEPTANCE |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | UAT-05C: targeted history scrub production (force-with-lease, đã thực thi), tài liệu. UAT-05B: preflight và dry run history scrub (Option B) trong clone cô lập, cập nhật tài liệu. UAT-05 trước đó: pilot license/portability closure, license convention docs, G23 re-sanitization, regression. Không đổi Paseo config / daemon / Flowly / golang-core source. Không tag v1.0.0. |
| Gates | UAT-01 GO · UAT-03 pilot CONDITIONAL (lock portability RESOLVED) · UAT-04 pilot completed · UAT-05 **CONDITIONAL GO** (L1–L9 accepted) · UAT-05C **CONDITIONAL GO** · G23-HIST reachable history **RESOLVED**; G23-GHCACHE, G23-CRED **OPEN** · G21 CLOSED · G21-LIC RESOLVED · G22/G23 current-tree RESOLVED · v1.0.0 **AWAITING FINAL ACCEPTANCE** |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng gửi yêu cầu GitHub Support ([soạn sẵn](reports/UAT-05C-production-history-remediation.md#6-yêu-cầu-github-support-đã-soạn-chưa-gửi)), chủ pilot xử lý credential seed dev ở golang-core, rồi Final Acceptance và quyền tag `v1.0.0` riêng. |
| Stop boundary | Sau commit/push tài liệu UAT-05C (fast-forward thường). Không rollback, không tag/publish v1.0.0. |
| Git Authorization | Commit/push báo cáo + evidence đã sanitize lên PSS `main`. Không commit golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01; Real Project Pilot onboarding; Global Management Skill; G21 closed; G21.2 rolled back.
- Negative skill selection PASS (Codex/Cursor/Antigravity).
- License/portability audit; golang-core remediation `e98c9b7` verified; convention `.agents/licenses/<skill-name>.LICENSE` documented.
- UAT-05 report; G23 second-scan clean; historical exposure assessed.
- UAT-05B: L1–L9 recorded as user-accepted; dry run history scrub PASS in isolated clone.
- UAT-05C: production history rewrite executed (`8a8b8b6`→`1000244`), tree identical, 12 gates + post-push clone verification PASS.
- G22 current-state docs reconciled; G23 working-tree evidence sanitized.
- Regression 8/8 PASS; Final Acceptance report updated.

## Pending tasks

- User Final Acceptance / quyền tag `v1.0.0`.
- GitHub Support cleanup (chưa gửi) và xác nhận purge.
- Credential seed dev của pilot: rotate/vô hiệu ở golang-core (G23-CRED).
- Flowly@ACP-V3 — deferred Paseo Ecosystem task.
- Kiro autonomous real-task via Paseo — NOT VERIFIED.

## Verification evidence

- [Release Readiness Verification](reports/release-readiness-verification.md)
- [Negative Skill Selection](reports/negative-skill-selection-verification.md)
- [License/Portability Audit](reports/license-portability-audit.md)
- [UAT-05 Final Acceptance](reports/UAT-05-final-acceptance.md)
- [UAT-05B History Remediation Preflight](reports/UAT-05B-history-remediation-preflight.md)
- [UAT-05C Production History Remediation](reports/UAT-05C-production-history-remediation.md)
- [FINAL Acceptance](reports/FINAL-acceptance.md)
- [G21 Closure](reports/g21-closure.md)
- [Antigravity Real Task](reports/antigravity-real-task-verification.md) (**Qualified PASS**)

## Blockers

- Final Acceptance chưa duyệt.
- Historical git evidence exposure confirmed on public repo (includes private pilot findings); reachable history đã scrub; cache GitHub và bản sao ngoài chưa thể đảm bảo. Wiki không có repo.
- Kiro-via-Paseo production discovery limitation remains (G21 closed, not reopened).

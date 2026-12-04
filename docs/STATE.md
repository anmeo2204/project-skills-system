# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot / Final Acceptance |
| Current task | A3 — Release Preflight (PSS-19) hoàn tất cục bộ, chờ Release Authorization |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | A3 preflight: ghi PSS-19, đồng bộ tài liệu và release notes, kiểm tra regression, liên kết và dữ liệu nhạy cảm, chuẩn bị tag và GitHub Release. Không commit, push, tag, publish. Không truy cập golang-core. |
| Gates | Technical Acceptance **CONDITIONAL GO** (L1–L9 **ACCEPTED**) · G23-HIST reachable history **RESOLVED** · Release Candidate **ACCEPTED** (PSS-19) · G23-CRED, G23-GHCACHE **OPEN / DEFERRED SECURITY RISKS** (không chặn phát hành) · A2 Final Acceptance **APPROVED WITH CONDITIONS** · Release Authorization **PENDING** · `v1.0.0` chưa phát hành. [Release gates](reports/FINAL-acceptance.md#release-gates) |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review diff A3 và cấp quyền riêng cho commit, push, tag, publish `v1.0.0`. Sau khi phát hành: A4 (exact change plan, chờ duyệt), A5. [A3 Release Preflight](reports/FINAL-acceptance.md#a3-release-preflight) |
| Stop boundary | A3 preflight hoàn tất cục bộ, trước commit, push, tag và publish. |
| Git Authorization | A1 (`a537954`), A2 (`4ee65f3`) và commit MIT (`7481066`) đã push. Commit/push A3 và Release Authorization cần quyền riêng. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01; Real Project Pilot onboarding; Global Management Skill; G21 closed; G21.2 rolled back.
- Negative skill selection PASS (Codex/Cursor/Antigravity).
- License/portability audit; golang-core remediation `e98c9b7` verified; convention `.agents/licenses/<skill-name>.LICENSE` documented.
- UAT-05 report; G23 second-scan clean; historical exposure assessed.
- UAT-05B: L1–L9 recorded as user-accepted; dry run history scrub PASS in isolated clone.
- UAT-05C: production history rewrite executed (`8a8b8b6`→`1000244`), tree identical, 12/12 safety gates + post-push clone verification PASS, 0 sensitive blobs reachable.
- G22 current-state docs reconciled; G23 working-tree evidence sanitized.
- Regression 8/8 PASS; Final Acceptance report updated.
- A1: documentation reconciliation **APPROVED** tại `a537954`. [PSS-17](decisions.md#pss-17--a2-final-acceptance)
- A2: hồ sơ **APPROVED** tại `4ee65f3`, giữ Final Acceptance **APPROVED WITH CONDITIONS**. [Báo cáo A2](reports/A2-final-acceptance-release-candidate-readiness.md)
- A3 preflight (PSS-19): Release Candidate chấp nhận, MIT giữ nguyên, G23-CRED/G23-GHCACHE chuyển sang OPEN / DEFERRED SECURITY RISKS, tài liệu và release notes đồng bộ, regression 8/8, 421 liên kết hợp lệ, quét dữ liệu nhạy cảm sạch. [PSS-19](decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred) · [A3 Release Preflight](reports/FINAL-acceptance.md#a3-release-preflight)

## Pending tasks

- A3: chờ Release Authorization riêng cho commit, push, tag, publish `v1.0.0`.
- A4: cập nhật Global Management Skill sau khi A3 phát hành thành công. Cần exact change plan và phê duyệt.
- A5: Quick Start thực tế, known limitations, maintenance policy, Final Closure Report, Maintenance Mode.
- G23-GHCACHE: **OPEN / DEFERRED SECURITY RISK.** [Yêu cầu GitHub Support đã soạn, chưa gửi](reports/UAT-05C-production-history-remediation.md#6-yêu-cầu-github-support-đã-soạn-chưa-gửi). Không chặn phát hành, chưa purge.
- G23-CRED: **OPEN / DEFERRED SECURITY RISK.** Credential seed dev của pilot chưa được xác minh vô hiệu. Không chặn phát hành. PSS không truy cập golang-core.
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
- [Release notes v1.0.0](release-notes-v1.0.0.md)
- [A2 Release Candidate Readiness](reports/A2-final-acceptance-release-candidate-readiness.md)
- [G21 Closure](reports/g21-closure.md)
- [Antigravity Real Task](reports/antigravity-real-task-verification.md) (**Qualified PASS**)

## Cổng còn mở và giới hạn đã chấp nhận

- Release Authorization đang chờ duyệt. G23-CRED và G23-GHCACHE là OPEN / DEFERRED SECURITY RISKS, không chặn phát hành. Bản sao bên thứ ba vẫn có thể tồn tại.
- Kiro-via-Paseo production discovery limitation đã được chấp nhận (G21 **CLOSED**). [L1–L9](reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9)

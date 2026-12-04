# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot / Final Acceptance |
| Current task | A1 — Final Documentation Reconciliation hoàn tất cục bộ, chờ review |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | A1 — Chỉnh và xác minh tài liệu cục bộ. |
| Gates | Technical Acceptance **CONDITIONAL GO** (UAT-05 và UAT-05C, L1–L9 **ACCEPTED**) · G23-HIST reachable history **RESOLVED** · Security Closure **OPEN** (G23-CRED, G23-GHCACHE) · Final Acceptance **AWAITING APPROVAL** · Release Authorization **PENDING** · `v1.0.0` chưa phát hành. [Release gates](reports/FINAL-acceptance.md#release-gates) |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review diff A1. Quyết định A2 — Final Acceptance thuộc người dùng. |
| Stop boundary | Diff A1 cục bộ, trước commit, push, tag và publish. |
| Git Authorization | A1 chỉ được chỉnh tài liệu cục bộ. Commit, push và release cần quyền riêng. |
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
- A1: đối chiếu trạng thái trong sáu tài liệu và rà soát diff, liên kết nội bộ, bằng chứng UAT. [Release gates](reports/FINAL-acceptance.md#release-gates)

## Pending tasks

- A2: người dùng quyết định Final Acceptance. Release Authorization cho `v1.0.0` cần phê duyệt riêng.
- G23-GHCACHE: [yêu cầu GitHub Support đã soạn, chưa gửi](reports/UAT-05C-production-history-remediation.md#6-yêu-cầu-github-support-đã-soạn-chưa-gửi). Cần xác minh purge hoặc ghi nhận chấp nhận tường minh rủi ro tồn dư trước phát hành.
- G23-CRED: phiên bảo mật riêng. Đề xuất cổng phát hành bắt buộc cần xác nhận độc lập rằng credential đã lộ không còn hợp lệ.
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

## Cổng còn mở và giới hạn đã chấp nhận

- Final Acceptance và Release Authorization đang chờ duyệt. Security Closure còn mở G23-CRED và G23-GHCACHE. Bản sao bên thứ ba vẫn có thể tồn tại.
- Kiro-via-Paseo production discovery limitation đã được chấp nhận (G21 **CLOSED**). [L1–L9](reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9)

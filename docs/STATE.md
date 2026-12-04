# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot / Final Acceptance |
| Current task | A3 — v1.0.0 Release |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | A2 — Ghi quyết định, đồng bộ tài liệu và kiểm tra độ sẵn sàng Release Candidate. |
| Gates | Technical Acceptance **CONDITIONAL GO** (L1–L9 **ACCEPTED**) · G23-HIST reachable history **RESOLVED** · Security Closure **OPEN** (G23-CRED, G23-GHCACHE) · A2 Final Acceptance **APPROVED WITH CONDITIONS** · Release Authorization **PENDING** · `v1.0.0` chưa phát hành. [Release gates](reports/FINAL-acceptance.md#release-gates) |
| Status | AWAITING_APPROVAL |
| Next action | Review báo cáo và diff A2. A3 chờ đáp ứng G23-CRED, G23-GHCACHE và Release Authorization riêng. [Kế hoạch A3](reports/A2-final-acceptance-release-candidate-readiness.md#kế-hoạch-a3) |
| Stop boundary | A2 hoàn tất cục bộ, trước commit, push, tag và publish. |
| Git Authorization | A1 đã push tại `a537954` và được chấp nhận. Commit/push A2 và Release Authorization cho A3 cần quyền riêng. |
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
- A2: ghi Final Acceptance **APPROVED WITH CONDITIONS**, kiểm tra Release Candidate và regression 8/8 PASS. [Báo cáo A2](reports/A2-final-acceptance-release-candidate-readiness.md)

## Pending tasks

- A3: chờ Release Authorization riêng cho `v1.0.0` sau khi đáp ứng hai điều kiện bảo mật.
- G23-GHCACHE: [yêu cầu GitHub Support đã soạn, chưa gửi](reports/UAT-05C-production-history-remediation.md#6-yêu-cầu-github-support-đã-soạn-chưa-gửi). Cần xác minh purge hoặc ghi nhận chấp nhận tường minh rủi ro tồn dư trước phát hành.
- G23-CRED: **Mandatory Release Gate**. Cần bằng chứng xác minh độc lập rằng credential đã lộ không còn hợp lệ.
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
- [A2 Release Candidate Readiness](reports/A2-final-acceptance-release-candidate-readiness.md)
- [G21 Closure](reports/g21-closure.md)
- [Antigravity Real Task](reports/antigravity-real-task-verification.md) (**Qualified PASS**)

## Cổng còn mở và giới hạn đã chấp nhận

- Release Authorization đang chờ duyệt. Security Closure còn mở G23-CRED và G23-GHCACHE. Bản sao bên thứ ba vẫn có thể tồn tại.
- Kiro-via-Paseo production discovery limitation đã được chấp nhận (G21 **CLOSED**). [L1–L9](reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9)

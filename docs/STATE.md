# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | M0–M6 và A1–A5 đã đóng |
| Current task | R2.3 — Paseo Native Runtime Acceptance **COMPLETED** |
| Development mode | Maintenance Mode theo [PSS-22](decisions.md#pss-22--a5-final-project-closure) |
| Approved scope | Người dùng duyệt R2.3: nghiệm thu runtime còn lại qua Paseo daemon/Desktop đã xác thực với Kiro và Antigravity trên fixture disposable, ứng viên `7363e23` giữ nguyên. [Maintenance Policy](maintenance.md) |
| Gates | Technical Acceptance **CONDITIONAL GO** (L1–L9 **ACCEPTED**) · G23-HIST reachable history **RESOLVED** · Release Candidate **ACCEPTED** (PSS-19) · G23-CRED, G23-GHCACHE **OPEN / DEFERRED SECURITY RISKS** (không chặn phát hành) · A2 Final Acceptance **APPROVED WITH CONDITIONS** · Release Authorization **GRANTED** (PSS-20) · `v1.0.0` **PUBLISHED**. [Release gates](reports/FINAL-acceptance.md#release-gates) |
| Status | MAINTENANCE_MODE · R2.3 AWAITING_APPROVAL |
| Next action | Người dùng review **CONDITIONAL GO** cho `v1.0.1` và các điều kiện L1 / Antigravity permit-brain. [Báo cáo R2.3](reports/R2.3-paseo-native-runtime-acceptance.md) |
| Stop boundary | Dừng sau R2.3 để người dùng review. Không tag hoặc release. |
| Git Authorization | Yêu cầu R2.3 cấp quyền commit và push thường báo cáo cùng evidence R2.3 lên `main`. Tag và release cần quyền riêng. |
| Last updated | 2026-12-05 (Asia/Ho_Chi_Minh) |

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
- A3: **COMPLETED**. Release [`v1.0.0`](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.0) tại `b5b0c70`, tag/peeled SHA, release, archive, URL gắn tag và smoke test đều PASS. [PSS-20](decisions.md#pss-20--release-authorization-v100-và-chuyển-sang-a4) · [Kết quả phát hành](reports/FINAL-acceptance.md#kết-quả-phát-hành)
- A4: **COMPLETED**. Global `manage-project-skills` cập nhật lên `v1.0.0` (2 tệp), Codex/Cursor/Kiro native/Antigravity đều PASS, skill khác không đổi, rollback không dùng. [PSS-21](decisions.md#pss-21--a4-global-management-skill-update) · [Báo cáo A4](reports/A4-global-management-skill-update.md)
- A5: **COMPLETED**. Quick Start, Maintenance Policy và báo cáo đóng dự án đã bàn giao. [Final Closure Report](reports/A5-final-closure.md)
- R1: **COMPLETED**. Cập nhật Management Skill và hợp đồng, 10/10 bài tự động và 8/8 kịch bản mô phỏng đạt. **CONDITIONAL GO** cho bàn giao, chờ review và quyền riêng cho R2. [Báo cáo R1](reports/R1-management-skill-improvement.md)
- R2: **COMPLETED**. Người dùng đã chấp nhận R1 tại `e102b82`. Hoàn thành tám ca Codex và năm lượt kiểm tra bổ sung, 13/13 snapshot fixture khớp và regression 10/10 đạt. **NO-GO** cho `v1.0.1` do kết quả runtime. Cross-agent dừng ở preflight theo cổng Codex. [Báo cáo R2](reports/R2-runtime-acceptance.md)
- R2.1: **COMPLETED**. Sửa nạp tài liệu theo nhu cầu, phân biệt thiếu phép kiểm thực thi với thiếu hướng dẫn, yêu cầu phê duyệt cụ thể và sửa fixture Ledger. Đạt 10/10 bài hồi quy, các ca chức năng Codex và probe phê duyệt có quyền ghi fixture. **CONDITIONAL GO** cho bước cross-agent, chờ review. [Báo cáo R2.1](reports/R2.1-targeted-remediation.md)
- R2.2: **COMPLETED**. Codex đạt nhánh nạp discovery, Cursor hoàn thành ba ca, Kiro bị chặn ở xác thực khi gửi prompt và Antigravity chưa hoàn tất báo cáo. 28/28 snapshot khớp, hồi quy 10/10 đạt. **NO-GO** cho phát hành tại ứng viên đã duyệt. [Báo cáo R2.2](reports/R2.2-cross-agent-acceptance.md)
- R2.3: **COMPLETED**. Paseo Desktop/daemon `0.18.1` xác thực; Kiro và Antigravity hoàn thành ca 03/08 trên fixture disposable; catalog `skills.sh` chỉ đọc đạt; snapshot và Global Skill production khớp. **CONDITIONAL GO** cho `v1.0.1`. [Báo cáo R2.3](reports/R2.3-paseo-native-runtime-acceptance.md)

## Pending tasks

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
- [A4 Update Plan](reports/A4-global-management-skill-update-plan.md)
- [A4 Result](reports/A4-global-management-skill-update.md)
- [Final Closure Report](reports/A5-final-closure.md)
- [R1 Management Skill Improvement](reports/R1-management-skill-improvement.md)
- [R2 Runtime Acceptance](reports/R2-runtime-acceptance.md)
- [R2.1 Targeted Remediation](reports/R2.1-targeted-remediation.md)
- [R2.2 Cross-Agent Acceptance](reports/R2.2-cross-agent-acceptance.md)
- [R2.3 Paseo Native Runtime Acceptance](reports/R2.3-paseo-native-runtime-acceptance.md)
- [A2 Release Candidate Readiness](reports/A2-final-acceptance-release-candidate-readiness.md)
- [G21 Closure](reports/g21-closure.md)
- [Antigravity Real Task](reports/antigravity-real-task-verification.md) (**Qualified PASS**)

## Cổng còn mở và giới hạn đã chấp nhận

- G23-CRED và G23-GHCACHE là OPEN / DEFERRED SECURITY RISKS, không chặn phát hành. Bản sao bên thứ ba vẫn có thể tồn tại.
- Kiro-via-Paseo production discovery limitation đã được chấp nhận (G21 **CLOSED**). [L1–L9](reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9)

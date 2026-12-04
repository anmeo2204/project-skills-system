# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Release v1.0.0 đã phát hành / A4 Global Skill Update (chuẩn bị) |
| Current task | A4 — Global Management Skill Update: chuẩn bị xong, chờ phê duyệt |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | A4 preparation chỉ đọc: kiểm kê, so sánh với tag `v1.0.0`, backup/diff/update/rollback plan, kế hoạch xác minh native discovery. Không thay đổi global filesystem, skill khác, provider hay Paseo. Không truy cập golang-core. |
| Gates | Technical Acceptance **CONDITIONAL GO** (L1–L9 **ACCEPTED**) · G23-HIST reachable history **RESOLVED** · Release Candidate **ACCEPTED** (PSS-19) · G23-CRED, G23-GHCACHE **OPEN / DEFERRED SECURITY RISKS** (không chặn phát hành) · A2 Final Acceptance **APPROVED WITH CONDITIONS** · Release Authorization **GRANTED** (PSS-20) · `v1.0.0` **PUBLISHED**. [Release gates](reports/FINAL-acceptance.md#release-gates) |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng duyệt [kế hoạch A4](reports/A4-global-management-skill-update-plan.md) (phạm vi ghi, cách cập nhật, 4 phiên xác minh, chính sách rollback). Sau A4: A5 Project Closure. |
| Stop boundary | Trước mọi thay đổi `~/.agents/skills/manage-project-skills`. |
| Git Authorization | Commit/push thường và release `v1.0.0` đã được cấp (PSS-20) và hoàn tất. Không force-push, không đổi tag. Thay đổi tiếp theo cần quyền theo từng phạm vi. |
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
- A3: **COMPLETED**. Release [`v1.0.0`](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.0) tại `b5b0c70`, tag/peeled SHA, release, archive, URL gắn tag và smoke test đều PASS. [PSS-20](decisions.md#pss-20--release-authorization-v100-và-chuyển-sang-a4) · [Kết quả phát hành](reports/FINAL-acceptance.md#kết-quả-phát-hành)
- A4 preparation: kiểm kê bản global (hai tệp khác `v1.0.0`), backup/diff/update/rollback plan. [Kế hoạch A4](reports/A4-global-management-skill-update-plan.md)

## Pending tasks

- A4: chờ phê duyệt kế hoạch để cập nhật Global Management Skill (2 tệp) và xác minh native discovery.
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
- [A4 Update Plan](reports/A4-global-management-skill-update-plan.md)
- [A2 Release Candidate Readiness](reports/A2-final-acceptance-release-candidate-readiness.md)
- [G21 Closure](reports/g21-closure.md)
- [Antigravity Real Task](reports/antigravity-real-task-verification.md) (**Qualified PASS**)

## Cổng còn mở và giới hạn đã chấp nhận

- G23-CRED và G23-GHCACHE là OPEN / DEFERRED SECURITY RISKS, không chặn phát hành. Bản sao bên thứ ba vẫn có thể tồn tại.
- Kiro-via-Paseo production discovery limitation đã được chấp nhận (G21 **CLOSED**). [L1–L9](reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9)

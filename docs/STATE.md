# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | M0–M6, A1–A5 và R1–R2.3 đã đóng |
| Current task | Release Authorization `v1.0.1` **COMPLETED** |
| Development mode | Maintenance Mode theo [PSS-22](decisions.md#pss-22--a5-final-project-closure) và [PSS-23](decisions.md#pss-23--release-authorization-v101) |
| Approved scope | Người dùng chấp nhận R2.3 CONDITIONAL GO, ủy quyền phát hành `v1.0.1` tại ứng viên Skill `7363e23`, không mở remediation mới trừ khi có lỗi chặn phát hành mới. [Maintenance Policy](maintenance.md) |
| Gates | Technical Acceptance **CONDITIONAL GO** (L1–L9 **ACCEPTED**) · G23-HIST reachable history **RESOLVED** · G23-CRED, G23-GHCACHE **OPEN / DEFERRED SECURITY RISKS** · `v1.0.0` **PUBLISHED** · `v1.0.1` **PUBLISHED** |
| Status | MAINTENANCE_MODE |
| Next action | Không có lượt phát triển tự động. Phân phối Global Management Skill `v1.0.1` cần phê duyệt riêng (không thuộc bản phát hành này). |
| Stop boundary | Dừng sau phát hành và closure `v1.0.1`. |
| Git Authorization | Commit/push tài liệu phát hành, annotated tag và GitHub Release `v1.0.1` theo ủy quyền release. Không force-push. |
| Last updated | 2026-12-05 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01; Real Project Pilot onboarding; Global Management Skill; G21 closed; G21.2 rolled back.
- Negative skill selection PASS (Codex/Cursor/Antigravity).
- License/portability audit; golang-core remediation `e98c9b7` verified; convention `.agents/licenses/<skill-name>.LICENSE` documented.
- UAT-05 report; G23 second-scan clean; historical exposure assessed.
- UAT-05B: L1–L9 recorded as user-accepted; dry run history scrub PASS in isolated clone.
- UAT-05C: production history rewrite executed (`8a8b8b6`→`1000244`), tree identical, 12/12 safety gates + post-push clone verification PASS, 0 sensitive blobs reachable.
- G22 current-state docs reconciled; G23 working-tree evidence sanitized.
- Regression baseline 8/8 PASS; sau R1 suite mở rộng **10/10 PASS**.
- A1–A5, `v1.0.0` published, Global update A4, Final Closure.
- R1–R2.3: Management Skill cải thiện và nghiệm thu runtime; **CONDITIONAL GO** cho `v1.0.1` được chấp nhận.
- Release `v1.0.1`: chuẩn bị tài liệu, tag, GitHub Release và closure. [Báo cáo closure](reports/R-release-v1.0.1-closure.md)

## Pending tasks

- G23-GHCACHE: **OPEN / DEFERRED SECURITY RISK.** [Yêu cầu GitHub Support đã soạn, chưa gửi](reports/UAT-05C-production-history-remediation.md#6-yêu-cầu-github-support-đã-soạn-chưa-gửi). Không chặn phát hành, chưa purge.
- G23-CRED: **OPEN / DEFERRED SECURITY RISK.** Credential seed dev của pilot chưa được xác minh vô hiệu. Không chặn phát hành. PSS không truy cập golang-core.
- Flowly@ACP-V3 — deferred Paseo Ecosystem task.
- Kiro autonomous real-task via Paseo — NOT VERIFIED.
- Phân phối Global Management Skill lên `v1.0.1` — cần phê duyệt riêng; **không** thực hiện trong lượt này.

## Verification evidence

- [Release notes v1.0.1](release-notes-v1.0.1.md)
- [R-release-v1.0.1-closure](reports/R-release-v1.0.1-closure.md)
- [R1 Management Skill Improvement](reports/R1-management-skill-improvement.md)
- [R2 Runtime Acceptance](reports/R2-runtime-acceptance.md)
- [R2.1 Targeted Remediation](reports/R2.1-targeted-remediation.md)
- [R2.2 Cross-Agent Acceptance](reports/R2.2-cross-agent-acceptance.md)
- [R2.3 Paseo Native Runtime Acceptance](reports/R2.3-paseo-native-runtime-acceptance.md)
- [FINAL Acceptance](reports/FINAL-acceptance.md)
- [Release notes v1.0.0](release-notes-v1.0.0.md)
- [A5 Final Closure](reports/A5-final-closure.md)

## Cổng còn mở và giới hạn đã chấp nhận

- G23-CRED và G23-GHCACHE là OPEN / DEFERRED SECURITY RISKS, không chặn phát hành. Bản sao bên thứ ba vẫn có thể tồn tại.
- Kiro-via-Paseo production discovery limitation đã được chấp nhận (G21 **CLOSED**, L1). [L1–L9](reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9)
- R2.3: không tuyên bố full native discovery catalog qua Paseo cho mọi provider.

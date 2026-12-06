# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Maintenance — T4 Technology-driven Discovery Runtime Verification |
| Current task | T4 Runtime Verification **COMPLETED** · chờ review |
| Development mode | Maintenance Mode theo [PSS-22](decisions.md#pss-22--a5-final-project-closure); phạm vi T4 được người dùng duyệt tường minh sau khi chấp nhận T3 |
| Approved scope | Kiểm chứng runtime Codex trên disposable fixtures cho ca 01–08 của T3; ghi báo cáo/evidence; commit/push. Không sửa candidate `b3d9da0`, Global Management Skill, PSS Manager, project thật; không cài Skill ngoài; không tạo tag/release `v1.0.2`. [T4](reports/T4-technology-driven-discovery-runtime.md) · [PSS-24](decisions.md#pss-24--technology-driven-discovery-t3) |
| Gates | `v1.0.0`/`v1.0.1` **PUBLISHED** · T3 Implementation **ACCEPTED** · T4 Runtime Verification **CONDITIONAL GO** · Release `v1.0.2` **AWAITING_APPROVAL** · G23-CRED/G23-GHCACHE **OPEN / DEFERRED** |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [báo cáo T4](reports/T4-technology-driven-discovery-runtime.md). Sau khi chấp nhận, cấp Release Authorization riêng nếu phát hành `v1.0.2` / cập nhật Global. |
| Stop boundary | Dừng sau T4 Runtime Verification Report. Không phát hành `v1.0.2`, không cập nhật Global. |
| Git Authorization | Commit/push báo cáo và evidence T4 lên `main`. Không force-push. Không tạo tag/release. |
| Last updated | 2026-12-06 (Asia/Ho_Chi_Minh) |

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
- T3 Technology-driven Discovery Implementation: Management Skill + references + docs/regression; unittest **11/11 PASS**; [báo cáo T3](reports/T3-technology-driven-discovery.md). Người dùng chấp nhận ở cấp implementation.
- T4 Runtime Verification (Codex ca 01–08): **CONDITIONAL GO**; [báo cáo T4](reports/T4-technology-driven-discovery-runtime.md); evidence đã sanitize.

## Pending tasks

- Review T4 và quyết định Release Authorization `v1.0.2` / phân phối Global — cần phê duyệt riêng.
- G23-GHCACHE: **OPEN / DEFERRED SECURITY RISK.**
- G23-CRED: **OPEN / DEFERRED SECURITY RISK.**
- Flowly@ACP-V3 — deferred Paseo Ecosystem task.
- Kiro autonomous real-task via Paseo — NOT VERIFIED.
- Cross-agent T4 mở rộng (Cursor/Kiro/Antigravity) — chưa thuộc lượt này.

## Verification evidence

- [T4 Technology-driven Discovery Runtime](reports/T4-technology-driven-discovery-runtime.md)
- [T4 evidence](reports/evidence/t4-technology-driven-discovery/runtime-evidence.json)
- [T3 Technology-driven Discovery](reports/T3-technology-driven-discovery.md)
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

- G23-CRED và G23-GHCACHE là OPEN / DEFERRED SECURITY RISKS.
- Kiro-via-Paseo production discovery limitation đã được chấp nhận (G21 **CLOSED**, L1).
- R2.3: không tuyên bố full native discovery catalog qua Paseo cho mọi provider.
- T4: chỉ Codex; ca 02 và 08 **PARTIAL**; release/global update cần quyền riêng.

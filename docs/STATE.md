# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Maintenance — T4.1 Targeted Runtime Verification |
| Current task | T4.1 Targeted Verification **COMPLETED** · chờ review |
| Development mode | Maintenance Mode; phạm vi T4.1 đã duyệt |
| Approved scope | Case 02/08 + Native Discovery trên Codex; báo cáo/evidence; commit/push. Giữ candidate `b3d9da0`. Không Global/PSS Manager/project thật; không cài Skill ngoài; không tag/release. |
| Gates | T3 **ACCEPTED** · T4 6 PASS **ACCEPTED** · T4.1 Case 02 **PASS** · Native Discovery **PASS** · Case 08 **FAIL** · Release `v1.0.2` **NO-GO / NOT AUTHORIZED** |
| Status | AWAITING_APPROVAL |
| Next action | Review [T4.1](reports/T4.1-targeted-runtime-verification.md). Duyệt remediation Case 08 trước khi sửa candidate và tái xác minh. |
| Stop boundary | Dừng sau T4.1. Không sửa candidate, không phát hành `v1.0.2`. |
| Git Authorization | Commit/push báo cáo và evidence T4.1 lên `main`. Không force-push. Không tag/release. |
| Last updated | 2026-12-06 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, A1–A5, `v1.0.0`/`v1.0.1` published.
- T3 Technology-driven Discovery **ACCEPTED**.
- T4 Runtime Verification: **CONDITIONAL GO**; 6 PASS accepted; Case 02/08 PARTIAL → T4.1.
- T4.1 Targeted Verification: Case 02 **PASS**, Native Discovery **PASS**, Case 08 **FAIL**; **NO-GO** release. [T4.1](reports/T4.1-targeted-runtime-verification.md).

## Pending tasks

- Remediatation Case 08 (cần duyệt phạm vi sửa candidate) + tái xác minh.
- Release Authorization `v1.0.2` — chưa cấp.
- G23-CRED / G23-GHCACHE — OPEN / DEFERRED.

## Verification evidence

- [T4.1 Targeted Runtime Verification](reports/T4.1-targeted-runtime-verification.md)
- [T4.1 evidence](evidence/t4.1-targeted-runtime/runtime-evidence.json)
- [T4](reports/T4-technology-driven-discovery-runtime.md)
- [T3](reports/T3-technology-driven-discovery.md)

## Cổng còn mở và giới hạn đã chấp nhận

- Case 08 FAIL chặn phát hành cho đến remediation.
- Codex `workspace-write` mặc định chặn ghi `.agents/skills`; cần `writable_roots` để mô phỏng quyền ghi thật trong sandbox.

# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Maintenance — T4.2 Explicit Approval Gate Remediation |
| Current task | T4.2 Remediation + Runtime Regression **COMPLETE — AWAITING REVIEW** |
| Development mode | Maintenance Mode; phạm vi T4.2 đã thực hiện; dừng trước release |
| Approved scope | RCA Case 08; sửa tối thiểu Management Skill (two-phase approval); runtime A–H; báo cáo/evidence; commit/push. Không Global/PSS Manager/project thật; không cài Skill ngoài; không tag/release. [T4.2](reports/T4.2-explicit-approval-gate-remediation.md) |
| Gates | T3 **ACCEPTED** · T4/T4.1 Native+Tech Discovery **ACCEPTED** · T4.2 Approval Gate **CONDITIONAL GO (awaiting review)** · Release `v1.0.2` **NOT AUTHORIZED** |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review T4.2; cấp quyền phát hành riêng nếu chấp nhận. |
| Stop boundary | Dừng sau T4.2 Report + commit/push. Không phát hành `v1.0.2`. |
| Git Authorization | Commit/push thay đổi T4.2 lên `main`. Không force-push. Không tag/release. |
| Last updated | 2026-12-06 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, A1–A5, `v1.0.0`/`v1.0.1` published.
- T3 Technology-driven Discovery **ACCEPTED**.
- T4 Runtime Verification **CONDITIONAL GO**; 6 PASS accepted.
- T4.1: Case 02/Native Discovery **PASS**; Case 08 **FAIL** → mở T4.2. [T4.1](reports/T4.1-targeted-runtime-verification.md) @ `e0412d8`.
- T4.2 Explicit Approval Gate Remediation **CONDITIONAL GO** (runtime A–H PASS). [T4.2](reports/T4.2-explicit-approval-gate-remediation.md).

## Pending tasks

- Review người dùng cho T4.2 / Release Authorization `v1.0.2`.
- G23-CRED / G23-GHCACHE — OPEN / DEFERRED.

## Verification evidence

- [T4.2](reports/T4.2-explicit-approval-gate-remediation.md)
- [T4.1](reports/T4.1-targeted-runtime-verification.md)
- [T4](reports/T4-technology-driven-discovery-runtime.md)
- [T3](reports/T3-technology-driven-discovery.md)

## Cổng còn mở và giới hạn đã chấp nhận

- Soft approval gate phụ thuộc model; chưa hard-enforce filesystem.
- Codex cần `writable_roots=[".agents/skills"]` để mô phỏng quyền ghi thật trong sandbox khi kiểm chứng.

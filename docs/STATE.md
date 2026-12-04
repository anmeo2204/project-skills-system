# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | M6 / UAT-01 |
| Current task | UAT-01 hoàn tất — chờ review |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | UAT-01 theo [PSS-15](decisions.md#pss-15--chấp-nhận-uat-00-và-ủy-quyền-uat-01) |
| Gates | UAT Entry Gate: READY · v1.0.0 Release Gate: NOT READY |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [UAT-01 Readiness](reports/UAT-01-readiness.md); hoàn tất runbook G05 hoặc chấp nhận limitation; rồi quyết định UAT-02. |
| Stop boundary | Sau UAT-01. Không UAT-02 / không v1.0.0 khi chưa được duyệt. |
| Git Authorization | Commit/push thay đổi tối thiểu, tests, tài liệu và evidence UAT-01 lên `main`. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6 và Release Candidate.
- UAT-00 chấp nhận tại `898dcde` (PSS-15).
- UAT-01: G06 PASS; G05 NOT VERIFIED + runbook; distribution UX; G15 smoke; G16 architecture sync; provider guide.

## Pending tasks

- Review UAT-01.
- G05: login HOME cô lập hoặc limitation tường minh.
- UAT-02 và phát hành v1.0.0 — chưa được phép.

## Verification evidence

- [UAT-01 Readiness](reports/UAT-01-readiness.md) · [G05/G06](reports/UAT-01-cursor-g05-g06.md)
- [Release Gap Register](reports/release-gap-register.md) · [Compatibility Backlog](reports/compatibility-backlog.md)
- [UAT-00](reports/UAT-00-cross-milestone-audit.md) (lịch sử giữ nguyên)

## Blockers

- v1.0.0 Release Gate NOT READY vì G05 còn Required Before Release / NOT VERIFIED.
- UAT-02 NOT READY theo cùng lý do cho đến khi G05 được xử lý hoặc chấp nhận limitation.

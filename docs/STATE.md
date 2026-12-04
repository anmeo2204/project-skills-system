# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | M6 / UAT-01 |
| Current task | UAT-01 hoàn tất — chờ review |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | UAT-01 theo [PSS-15](decisions.md#pss-15--chấp-nhận-uat-00-và-ủy-quyền-uat-01) |
| Gates | UAT Entry Gate: READY · v1.0.0 Release Gate: NOT READY |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [G05 auth analysis](reports/UAT-01-g05-auth-analysis.md) và chọn ALT-1 / ALT-2 / ALT-3; không xóa Keychain trừ quyết định riêng. |
| Stop boundary | Sau UAT-01. Không UAT-02 / không v1.0.0 khi chưa được duyệt. |
| Git Authorization | Commit/push thay đổi tối thiểu, tests, tài liệu và evidence UAT-01 lên `main`. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6 và Release Candidate.
- UAT-00 chấp nhận tại `898dcde` (PSS-15).
- UAT-01: G06 PASS; G05 NOT VERIFIED + runbook; distribution UX; G15 smoke; G16 architecture sync; provider guide.

## Pending tasks

- Review UAT-01.
- G05: phê duyệt ALT-1 (limitation), ALT-2 (file-store login tự thử), hoặc ALT-3 (probe tạm `~/.cursor/skills`).
- UAT-02 và phát hành v1.0.0 — chưa được phép.

## Verification evidence

- [UAT-01 Readiness](reports/UAT-01-readiness.md) · [G05/G06](reports/UAT-01-cursor-g05-g06.md) · [G05 auth analysis](reports/UAT-01-g05-auth-analysis.md)
- [Release Gap Register](reports/release-gap-register.md) · [Compatibility Backlog](reports/compatibility-backlog.md)
- [UAT-00](reports/UAT-00-cross-milestone-audit.md) (lịch sử giữ nguyên)

## Blockers

- v1.0.0 Release Gate NOT READY vì G05 còn Required Before Release / NOT VERIFIED (macOS Keychain không cô lập theo HOME).
- UAT-02 NOT READY đến khi có phê duyệt ALT-1/2/3.

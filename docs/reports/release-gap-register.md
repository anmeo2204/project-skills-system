# Release Gap Register

Cập nhật sau [G21 Closure](g21-closure.md) · [Antigravity Real Task](antigravity-real-task-verification.md) · [G21.2](g21-2-kiro-acp-v3-production-verification.md) · [UAT-01 Closure](UAT-01-closure.md)

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Chặn phát hành đến khi xử lý hoặc chấp nhận tường minh |
| REQUIRED BEFORE RELEASE | Tiêu chí bắt buộc trước release |
| ACCEPTED LIMITATION | Limitation đã ghi / chấp nhận trong phạm vi |
| DEFERRED IMPROVEMENT | Hoãn lại |
| RESOLVED | Đã PASS / xử lý |
| NOT VERIFIED | Chưa PASS |
| CLOSED | Điều tra/đóng trong phạm vi đã ghi |

## Sổ đăng ký

| ID | Mục | Phân loại | Ghi chú |
| --- | --- | --- | --- |
| G01–G04 | Lifecycle, runtime, Antigravity global, Kiro symlink | RESOLVED | M3–M4 |
| G05 | Cursor Global Management Skill | **RESOLVED** | ALT-3 Steps 1–3 PASS + cleanup |
| G06 | Cursor Native Skill Discovery | **RESOLVED** | UAT-01 PASS |
| G07 | Cursor ACP Loading | RESOLVED | M6 |
| G08 | Kiro nested CWD | DEFERRED / limitation | Workaround Git root |
| G09 | Antigravity Picker | DEFERRED | — |
| G10 | Cursor Desktop / Picker | DEFERRED | — |
| G11 | Portability máy vật lý | ACCEPTED LIMITATION (đề xuất) | Path-B only |
| G12–G14 | Catalog biến động; conflict ngữ nghĩa; token estimate | ACCEPTED LIMITATION | — |
| G15 | Lifecycle smoke + isolation | **RESOLVED** | Isolated HOME/npm/XDG |
| G16 | architecture.md | **RESOLVED** | — |
| G17–G18 | Lịch sử matrix; stack markers | ACCEPTED LIMITATION | — |
| G19 | v1.0.0 chưa duyệt | RELEASE BLOCKER (governance) | AWAITING FINAL ACCEPTANCE |
| G20 | Regression | RESOLVED | 8/8 PASS |
| G21 | Paseo / Kiro ACP Discovery trên `.agents` | **CLOSED** | Matrix in [g21-closure.md](g21-closure.md): Native V3 supported; ACP V3 discovery/load verified; Paseo V3 qualified; Paseo V2 shared-path limitation; Flowly@V3 deferred (cause unverified); Kiro autonomy via Paseo not verified. Production remains rolled-back V2+`--trust-tools`. |
| G21.1 | Paseo migrate plan Kiro ACP → V3 + Flowly | **CONDITIONAL GO** (plan) | Preflight only |
| G21.2 | Production V3 migrate + Flowly preserve | **NO-GO** (rolled back) | Skills PASS on V3; Flowly MCP absent (cause unverified); baseline restored — [verification](g21-2-kiro-acp-v3-production-verification.md). Pending: `restartRequiredPaths` for Flowly plugins; post-rollback Flowly invoke not re-verified. |
| G21-AGY | Antigravity real-task skill selection on golang-core | **RESOLVED** | PASS — [antigravity-real-task-verification.md](antigravity-real-task-verification.md) |
| G22 | Stale historical UAT wording vs current gates | **REQUIRED BEFORE RELEASE** | Public docs must not leave stale readiness claims |
| G23 | Evidence sanitization for public repo | **REQUIRED BEFORE RELEASE** | Paths/emails/session ids must be sanitized before commit |

## Cổng

| Cổng | Trạng thái |
| --- | --- |
| UAT-01 | GO |
| UAT-02 Entry | READY (pilot đang chạy) |
| UAT-03 | AWAITING_APPROVAL |
| v1.0.0 Release | AWAITING FINAL ACCEPTANCE |

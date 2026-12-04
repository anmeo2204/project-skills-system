# Release Gap Register

Cập nhật sau [Kiro Runtime Discovery Investigation](kiro-runtime-discovery-investigation.md) · [UAT-01 Closure](UAT-01-closure.md)

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Chặn phát hành đến khi xử lý hoặc chấp nhận tường minh |
| REQUIRED BEFORE RELEASE | Tiêu chí bắt buộc trước release |
| ACCEPTED LIMITATION | Limitation đã ghi / chấp nhận trong phạm vi |
| DEFERRED IMPROVEMENT | Hoãn lại |
| RESOLVED | Đã PASS / xử lý |
| NOT VERIFIED | Chưa PASS |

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
| G21 | Paseo Kiro Discovery trên `.agents` (user + project) | **NOT VERIFIED** / PARTIAL | Native chat PASS; Paseo ACP catalog ≡ `~/.kiro/skills` only — [investigation](kiro-runtime-discovery-investigation.md) |

## Cổng

| Cổng | Trạng thái |
| --- | --- |
| UAT-01 | GO |
| UAT-02 Entry | READY (pilot đang chạy) |
| UAT-03 | AWAITING_APPROVAL |
| v1.0.0 Release | AWAITING FINAL ACCEPTANCE |

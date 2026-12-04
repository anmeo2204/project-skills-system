# Release Gap Register

Cập nhật UAT-01 · Baseline audit UAT-00 tại `8ce2858` / `898dcde` · [PSS-15](../decisions.md#pss-15--chấp-nhận-uat-00-và-ủy-quyền-uat-01)

Lịch sử phân loại UAT-00 được giữ. Các dòng dưới phản ánh trạng thái sau UAT-01.

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Ngăn phát hành đến khi xử lý hoặc người dùng chấp nhận rủi ro tường minh |
| REQUIRED BEFORE RELEASE | Thuộc tiêu chí Required Verification Before Release; không tự miễn |
| ACCEPTED LIMITATION | Đã chấp nhận trong phạm vi đã nêu |
| DEFERRED IMPROVEMENT | Cải tiến hoãn lại |
| RESOLVED | Đã có evidence PASS / đã xử lý |
| NOT VERIFIED | Chưa PASS |

## Sổ đăng ký

| ID | Mục | Phân loại | Evidence / ghi chú |
| --- | --- | --- | --- |
| G01–G04 | Lifecycle, runtime, Antigravity global, Kiro symlink | RESOLVED | M3–M4 |
| G05 | Cursor Global Management Skill Distribution | REQUIRED BEFORE RELEASE · **NOT VERIFIED** | Official path OK; macOS Keychain dùng chung khiến isolated HOME login fail (exit 154). Limitation auth — chờ ALT-1/2/3. [Auth analysis](UAT-01-g05-auth-analysis.md) |
| G06 | Cursor Native Skill Discovery (bắt buộc) | **RESOLVED** (PASS) | Catalog session project `.agents/skills/`; tách khỏi G10. UAT-01 |
| G07 | Cursor ACP Loading | RESOLVED | M6 |
| G08 | Kiro nested CWD | DEFERRED / limitation workaround | — |
| G09 | Antigravity Picker | DEFERRED | — |
| G10 | Cursor Desktop / interactive Picker | DEFERRED | Tách khỏi G06 theo PSS-15 |
| G11 | Portability máy vật lý | ACCEPTED LIMITATION (đề xuất) | Path-B cùng host |
| G12–G14 | Catalog biến động; conflict ngữ nghĩa; token estimate | ACCEPTED LIMITATION | — |
| G15 | Lifecycle automated smoke | **RESOLVED** | `tests/test_skill_lifecycle_smoke.py` |
| G16 | architecture.md lệch PSS-07 | **RESOLVED** | Đồng bộ UAT-01 |
| G17–G18 | Lịch sử M4 matrix; stack markers | ACCEPTED LIMITATION | — |
| G19 | v1.0.0 chưa duyệt | RELEASE BLOCKER (governance) | Đúng thiết kế |
| G20 | Regression suite | RESOLVED | Unittest sau UAT-01 |

## Cổng

| Cổng | Trạng thái |
| --- | --- |
| UAT Entry Gate | READY (PSS-15) |
| UAT-02 readiness | NOT READY — chờ G05 |
| v1.0.0 Release Gate | NOT READY |

# M3 Closure Report — Skill Lifecycle

- **Mục tiêu và phạm vi** — Quản lý vòng đời Skills cấp project theo phê duyệt, bảo toàn nội dung và có thể phục hồi. Chỉ thử thay đổi Skill trong fixture cô lập theo [PSS-10](../decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại).
- **Deliverables** — [Quy trình vòng đời Skills](../skill-lifecycle.md) và [verification evidence](M3-lifecycle-verification.md). Quy trình tái sử dụng Skills CLI và snapshot theo [PSS-08](../decisions.md#pss-08--phê-duyệt-thay-đổi-tài-nguyên).

| Acceptance criterion | Task và bằng chứng | Kết quả |
| --- | --- | --- |
| Thao tác lifecycle có phạm vi được duyệt | Skills CLI verification, Safe Install, Update Check, Safe Update, Remove, Custom Skill Creation. Xác minh CLI cố định, phát hiện trùng đích, scope và diff, kiểm tra revision trước ghi, gỡ có consumer và tạo lặp. | PASS |
| Lưu được nguồn và phiên bản | Inventory và Source Tracking. So layout đĩa với `list --json`, lock project, locator và hash snapshot đã review cho từng revision fixture. | PASS |
| Phục hồi được nội dung có trước sau lỗi dở dang | Restore và Rollback. Cố ý gây lỗi ghi lock sau khi canonical bị thay thế, phục hồi canonical và so toàn bộ manifest. Ca local edit dừng; ca restore từ lock kiểm chứng riêng trên nguồn được cố định. | PASS |
| Bảo toàn tài nguyên ngoài phạm vi | Các thao tác được kiểm tra bằng manifest. Lệnh update gốc mở rộng đích trong ca đo và được hoàn tác. Quy trình áp dụng bản đã duyệt qua `add` tường minh, khớp diff theo scope. | PASS |

Rủi ro vận hành gồm đích tự phát hiện của `update`, phạm vi consumer của `remove` và khả năng lỗi lock sau ghi. Quy trình kiểm soát bằng đích chọn tường minh, kiểm kê consumer, bản nguồn đã review và snapshot trước thay đổi. M3 đo trên macOS với local và well-known fixture. M4 cần xác minh runtime thực, gồm đích global Antigravity CLI, phạm vi scan Cursor và symlink Kiro. [Điều kiện M0](M0-closure.md#kết-luận--conditional-go)

## Kết luận — GO

Tất cả tiêu chí M3 đạt PASS trong phạm vi cấp trước. Có evidence cho các trường hợp lớp ghi CLI mở rộng đích và lỗi giữa chừng, cùng quy trình giới hạn đích và phục hồi đã thử. Các kết quả đủ để bắt đầu M4 theo quyền cấp trước tại PSS-10.

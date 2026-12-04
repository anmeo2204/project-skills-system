# Làm việc với Project Skills System

Đọc [STATE.md](docs/STATE.md) để xác định task và phạm vi được duyệt. Đọc [roadmap](docs/roadmap.md), [quyết định liên quan](docs/decisions.md) và [quy trình chạy theo lịch](docs/SCHEDULE.md) trước khi làm việc. Áp dụng [mô hình bảo mật](docs/security-model.md) khi tiếp cận nguồn ngoài hoặc khi thao tác có thể thay đổi dữ liệu.

Khi STATE là `MAINTENANCE_MODE`, kết thúc mọi lượt phát triển tự động. Chỉ bắt đầu công việc bảo trì có phạm vi được người dùng duyệt. [Maintenance Policy](docs/maintenance.md)

- Tra `.agents/rules/` theo phạm vi đường dẫn hoặc công việc trước khi thay đổi.
- Tra `.agents/knowledge/` theo chủ đề khi cần bối cảnh project.
- Khi cần quy trình, đối chiếu `.agents/skills/` rồi đọc thân skill được chọn.
- Thực hiện task hiện tại trong milestone được duyệt. Giữ lại nội dung hiện có và chỉ sửa phần thuộc phạm vi của task.
- Xác minh quyền ghi độc quyền trước khi thay đổi tệp. Cập nhật state và dẫn chứng trong cùng lượt giữ khóa.
- Phân biệt yêu cầu đã chốt, giả thuyết và kết quả đã có bằng chứng. Mọi nhận định về native integration phải ghi rõ agent, phiên bản, môi trường và cách kiểm tra.
- Chỉ người dùng có quyền duyệt milestone. Direct Agent Development áp dụng quyền cấp trước khi đủ mọi điều kiện đã ghi nhận. Commit, push và release cần quyền riêng cho từng thao tác.
- Người dùng đã chấp nhận M1 và M2. Quyền hiện hành cho roadmap còn lại nằm tại [PSS-10](docs/decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại) và [quy trình Development Schedule](docs/SCHEDULE.md#quyền-triển-khai-roadmap-còn-lại). Chỉ tự chuyển M3 → M4 → M5 → M6 khi qua cổng tương ứng. Dừng chờ người dùng nếu cổng chưa đạt, hoặc khi tới M6 Release Gate ở trạng thái `AWAITING_APPROVAL`. Phát hành v1.0.0 cần phê duyệt riêng.

Các tài liệu kiến trúc mô tả cấu trúc đích của project áp dụng PSS. Workspace contract và cách khởi tạo cấu trúc đó thuộc M1.

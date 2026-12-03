# Làm việc với Project Skills System

Đọc [STATE.md](docs/STATE.md) để xác định task và phạm vi được duyệt. Đọc [roadmap](docs/roadmap.md), [quyết định liên quan](docs/decisions.md) và [quy trình chạy theo lịch](docs/SCHEDULE.md) trước khi làm việc. Áp dụng [mô hình bảo mật](docs/security-model.md) khi tiếp cận nguồn ngoài hoặc khi thao tác có thể thay đổi dữ liệu.

- Thực hiện task hiện tại trong milestone được duyệt. Giữ lại nội dung hiện có và chỉ sửa phần thuộc phạm vi của task.
- Xác minh quyền ghi độc quyền trước khi thay đổi tệp. Cập nhật state và dẫn chứng trong cùng lượt giữ khóa.
- Phân biệt yêu cầu đã chốt, giả thuyết và kết quả đã có bằng chứng. Mọi nhận định về native integration phải ghi rõ agent, phiên bản, môi trường và cách kiểm tra.
- Dừng tại cổng duyệt milestone. Chỉ người dùng được mở milestone tiếp theo. Commit, push và release cần quyền riêng cho từng thao tác.

Các tài liệu kiến trúc mô tả cấu trúc đích của project áp dụng PSS. Workspace contract và cách khởi tạo cấu trúc đó thuộc M1.

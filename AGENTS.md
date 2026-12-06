# Làm việc với Project Skills System

PSS đang ở `MAINTENANCE_MODE`. Không tự mở lượt phát triển. Chỉ làm việc bảo trì có phạm vi được người dùng duyệt. Đọc [STATE.md](docs/STATE.md) và [Maintenance Policy](docs/maintenance.md) trước khi làm. Lấy khóa theo [quy trình ghi](docs/SCHEDULE.md#đầu-lượt-và-quyền-ghi). Áp dụng [mô hình bảo mật](docs/security-model.md) khi tiếp cận nguồn ngoài hoặc khi thao tác có thể thay đổi dữ liệu.

- Tra `.agents/rules/` theo phạm vi đường dẫn hoặc công việc trước khi thay đổi.
- Tra `.agents/knowledge/` theo chủ đề khi cần bối cảnh project.
- Khi cần quy trình, đối chiếu `.agents/skills/` rồi đọc thân skill được chọn.
- Giữ lại nội dung hiện có và chỉ sửa phần thuộc phạm vi đã duyệt. Cập nhật STATE và dẫn chứng trong cùng lượt giữ khóa.
- Phân biệt yêu cầu đã chốt, giả thuyết và kết quả đã có bằng chứng. Mọi nhận định về native integration phải ghi rõ agent, phiên bản, môi trường và cách kiểm tra.
- Commit, push và release cần quyền riêng cho từng thao tác.

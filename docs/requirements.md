# Yêu cầu PSS

## Yêu cầu đã xác định

- Thiết kế mới hoàn toàn và đánh giá giải pháp theo nhu cầu của PSS. Mọi đề xuất tái sử dụng từ PSK, SLP hoặc hệ thống trước đây cần được đánh giá riêng.
- `.agents/` là nguồn chuẩn cho tài nguyên thuộc project dùng chung giữa các agent. Skills mô tả cách làm việc, Rules quy định ràng buộc, Knowledge cung cấp kiến thức và bối cảnh. `AGENTS.md` là điểm vào cấp project.
- Ưu tiên cơ chế native của từng agent, nạp nội dung theo nhu cầu và giảm sao chép. PSS phải vận hành độc lập với Paseo Runtime và dùng được cho nhiều stack.
- Bảo toàn tệp hiện có. Khởi tạo lặp lại phải giữ nguyên nội dung và tiến độ. Mọi thay đổi tài nguyên phải có phạm vi phê duyệt rõ ràng và có bằng chứng kiểm tra.
- Hỗ trợ đánh giá trên Codex, Cursor, Kiro và Antigravity. Báo cáo phải phân biệt Accessibility, Discovery, Selection, Loading, Execution và Runtime Integration.

Các pilot và bộ xác minh cần bao phủ Common Engineering, Laravel, Filament, Livewire, Golang, Gin, ReactJS, Next.js, Angular, WordPress, project nhiều stack và project trống. Thiết kế dùng hợp đồng chung cho mọi stack.

## Phương án cần nghiên cứu ở M0

- `manage-project-skills` là tên dự kiến cho Management Skill. Phạm vi dự kiến gồm phân tích project, kiểm kê tài nguyên, xác định nhu cầu, tìm kiếm, đánh giá, đề xuất và quản lý thay đổi đã được phê duyệt.
- Ưu tiên đánh giá Find Skills và Vercel Skills CLI trước. M0 cần xác minh lệnh, đường dẫn đích, dữ liệu theo dõi nguồn và giới hạn thực tế trước khi đề xuất tích hợp.
- Cơ chế tiếp cận nguồn chuẩn, phân phối Management Skill, xử lý xung đột, quyền và giới hạn Progressive Loading còn cần bằng chứng theo từng agent.
- Backend, Database, Dashboard, Paseo Plugin, Catalog Engine, Scanner Engine, Recommendation Engine và Package Manager riêng nằm ngoài phạm vi mặc định. Nếu nghiên cứu phát hiện thiếu sót cần đến một thành phần mới, đưa bằng chứng và phương án vào quyết định để người dùng xem xét.

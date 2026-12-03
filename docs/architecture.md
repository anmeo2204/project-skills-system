# Kiến trúc PSS

## Ranh giới đã xác định

| Thành phần | Vai trò |
| --- | --- |
| `AGENTS.md` | Điểm vào cấp project, chỉ dẫn tới tài nguyên và quy tắc cần thiết. |
| `.agents/skills/` | Nguồn chuẩn cho hướng dẫn thực hiện công việc. |
| `.agents/rules/` | Nguồn chuẩn cho quy tắc và ràng buộc thuộc project. |
| `.agents/knowledge/` | Nguồn chuẩn cho kiến thức và bối cảnh thuộc project. |

Agent sử dụng cơ chế native phù hợp với sản phẩm và phiên bản. Mọi cấu hình hoặc ánh xạ được chọn phải giữ một nơi chỉnh sửa nội dung gốc. Điểm vào cấp project nên đủ ngắn để định hướng, và phần chi tiết được đọc khi task cần. Paseo điều phối các lượt phát triển PSS. Workspace và cơ chế sử dụng tài nguyên của agent phải hoạt động độc lập với bộ điều phối.

## Sáu chiều cần đo riêng

| Chiều | Câu hỏi kiểm chứng |
| --- | --- |
| Accessibility | Agent có quyền và có thể đọc tài nguyên từ đường dẫn nguồn hoặc ánh xạ không? |
| Discovery | Agent tự liệt kê hoặc nhận diện tài nguyên qua cơ chế native nào, ở phạm vi nào? |
| Selection | Tài nguyên được chọn tự động, được gọi tường minh hay cần người dùng lựa chọn dưới điều kiện nào? |
| Loading | Metadata, hướng dẫn đầy đủ và tài liệu đi kèm được đưa vào ngữ cảnh ở thời điểm nào? |
| Execution | Agent có thể làm theo hướng dẫn hoặc gọi script/công cụ nào, với quyền và phê duyệt nào? |
| Runtime Integration | Cấu hình, phiên bản, môi trường chạy và lớp điều phối ảnh hưởng đến hành vi nào? |

Bằng chứng của một chiều chỉ xác nhận chiều đó. M0.5 ghi từng chiều theo loại tài nguyên và agent, kèm phạm vi, phiên bản, nguồn, điều kiện tái lập và trạng thái xác minh. M4 kiểm tra lại bằng các task thực tế.

## Lựa chọn còn mở

- So sánh đọc trực tiếp `.agents/`, tham chiếu từ điểm vào và ánh xạ native khi cần. M0 đánh giá đường dẫn, ưu tiên, khả năng di chuyển và hành vi trên worktree trước khi chọn.
- Đề xuất luồng Management Skill theo thứ tự phân tích, kiểm kê, xác định nhu cầu, tìm và đánh giá, đề xuất, rồi áp dụng thay đổi đã duyệt. M0 xác định phần Find Skills và Skills CLI có thể đảm nhận và phần cần viết ở cấp hướng dẫn.
- Chốt hợp đồng dữ liệu tối thiểu cho tính sở hữu, nguồn, phiên bản, cập nhật và phục hồi sau khi có kết quả nghiên cứu CLI và tiêu chuẩn.

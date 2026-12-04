---
name: manage-project-skills
description: Analyze a project's needs and existing skills, then find, evaluate, and recommend skills for confirmed workflow gaps. Use when asked to review skill coverage or suggest a skill for a project.
---

# Quản lý đề xuất Skills

1. Xác nhận project root, công việc cần hỗ trợ, kết quả mong muốn và phạm vi chỉ đọc. Đọc chỉ dẫn project cùng phần liên quan của README, manifest hoặc tài liệu quy trình để xác định stack và ràng buộc. Phân biệt dấu hiệu đã kiểm tra với giả thuyết. Hỏi người dùng khi thiếu thông tin làm thay đổi kết luận.
2. Kiểm kê thư mục `.agents/skills/` của project. Ghi đường dẫn, tên và mô tả từ frontmatter của từng `SKILL.md` có thể đọc an toàn. Nếu người dùng đã chỉ rõ nguồn kiểm kê khác trong project, ghi riêng nguồn đó và gộp trùng theo tài nguyên canonical đã xác minh. Báo mục thiếu metadata, sai loại hoặc có liên kết chưa kiểm tra. Tránh đọc đệ quy thư mục kèm theo.
3. Đối chiếu từng nhu cầu với danh sách skill. Chỉ đọc thân `SKILL.md` của skill có khả năng bao phủ để kiểm tra độ phù hợp hoặc trùng lặp. Ghi nhu cầu đã được bao phủ, khoảng trống có bằng chứng và điểm chưa chắc chắn. Nếu đã đủ coverage, trả kết quả kiểm kê và căn cứ.
4. Khi có khoảng trống, đọc [Find Skills và đánh giá ứng viên](references/discovery-review.md). Dùng từ khóa công khai để tìm, xem tĩnh nguồn phù hợp ở revision nhận diện được (kể cả license/notice upstream và nhu cầu lưu ngoài tại `.agents/licenses/<skill-name>.LICENSE` nếu CLI không sao chép cùng skill) và ghi quyết định theo mẫu trong tài liệu đó. Khi không thể tra cứu, ghi trạng thái chưa xác minh.
5. Bàn giao đề xuất cho người dùng. Việc áp dụng cần phê duyệt và quy trình lifecycle riêng. Giữ nguyên workspace trong lượt đề xuất.

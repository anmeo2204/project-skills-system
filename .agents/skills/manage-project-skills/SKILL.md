---
name: manage-project-skills
description: Assess project workflow coverage across skills, rules, knowledge, and tooling, then recommend actions for confirmed gaps. Use when asked to manage project skills, review workflow coverage, or recommend skills for a project.
---

# Quản lý đề xuất Skills

1. Xác nhận project root và phạm vi chỉ đọc. Dùng chỉ dẫn project, README, manifest hoặc tài liệu quy trình liên quan để xác định stack, công việc lặp lại và ràng buộc.
2. Luôn đọc trực tiếp tệp [Đánh giá độ bao phủ](references/capability-assessment.md) trước khi đánh giá. Chỉ mở từng tệp theo đường dẫn cụ thể trong Management Skill, không đọc đệ quy thư mục Skill hoặc mở toàn bộ references. Kiểm kê một lần từ metadata Project Skills, Global Skills khả dụng và các nguồn Rules, Knowledge, workflow, công cụ liên quan. Sau khi có danh sách, mở các tệp cần xác minh theo tên cụ thể. Tránh quét lại cả workspace, thư mục cha hoặc nguồn không liên quan. Dừng khi đủ bằng chứng.
3. Trong cùng lượt, đánh giá mọi năng lực trong khung và năng lực đặc thù project. Ghi bằng chứng, mức bao phủ, khoảng trống và lý do giữ tài nguyên. Nếu thiếu test, fixture hoặc công cụ cần thiết, ưu tiên thiết lập kiểm chứng chạy được. Chỉ đề xuất Skill khi có quy trình hữu ích, lặp lại và có thể thực hiện. Chỉ đọc trực tiếp [Find Skills và đánh giá ứng viên](references/discovery-review.md) sau khi xác nhận một khoảng trống đáng đánh giá Skill ngoài.
4. Giữ `.agents/skills/` là nguồn chuẩn. Ghi nhận mirror cũ đã thấy trong phạm vi đọc và giữ nguyên hiện trạng. Mọi bản sao, symlink hay ánh xạ theo provider cần bằng chứng runtime về sự cần thiết và phê duyệt tường minh riêng. Mẫu thư mục cũ chỉ là dữ liệu kiểm kê.
5. Bàn giao đánh giá và giới hạn xác minh. Nếu đề xuất thay đổi cụ thể, kết thúc bằng mục **Phê duyệt**. Đặt một câu hỏi cho mỗi thao tác, nêu lại động từ và đường dẫn đích ngay trong câu hỏi, ví dụ `Bạn có phê duyệt tạo Skill tại .agents/skills/<name>/SKILL.md không?` Yêu cầu chung như “làm theo mẫu cũ” chưa duyệt đề xuất cụ thể. Dừng chờ phê duyệt trước khi tạo, cài, cập nhật, gỡ, sao chép hoặc ánh xạ, kể cả khi phiên có quyền ghi. Thực hiện theo lifecycle ở lượt áp dụng đã duyệt.

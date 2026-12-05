---
name: manage-project-skills
description: Assess project workflow coverage across skills, rules, knowledge, and tooling, then recommend actions for confirmed gaps. Use when asked to manage project skills, review workflow coverage, or recommend skills for a project.
---

# Quản lý đề xuất Skills

1. Xác nhận project root và phạm vi chỉ đọc. Dùng chỉ dẫn project, README, manifest hoặc tài liệu quy trình liên quan để xác định stack, công việc lặp lại và ràng buộc.
2. Mở [Đánh giá độ bao phủ](references/capability-assessment.md). Kiểm kê metadata của Project Skills tại `.agents/skills/` và Global Skills hiện có thể dùng, rồi đối chiếu với Rules, Knowledge, workflow và công cụ hiện có. Chỉ đọc thân skill và tài liệu liên quan khi cần kiểm chứng. Báo nguồn không đọc được, metadata lỗi và liên kết chưa kiểm tra.
3. Trong cùng lượt, đánh giá mọi năng lực trong khung và năng lực đặc thù project. Ghi bằng chứng, mức bao phủ, khoảng trống đáng xử lý và lý do giữ tài nguyên hiện có. Với mỗi khoảng trống, cân nhắc tái sử dụng, cải tiến skill, cài skill ngoài, đề xuất skill nội bộ hoặc hoãn. Chỉ mở [Find Skills và đánh giá ứng viên](references/discovery-review.md) khi ứng viên ngoài có thể giúp xử lý khoảng trống đã xác minh.
4. Giữ `.agents/skills/` là nguồn chuẩn. Ghi nhận mirror cũ đã thấy trong phạm vi đọc và giữ nguyên hiện trạng. Mọi bản sao, symlink hay ánh xạ theo provider cần bằng chứng runtime về sự cần thiết và phê duyệt tường minh riêng. Mẫu thư mục cũ chỉ là dữ liệu kiểm kê.
5. Bàn giao đánh giá, đề xuất kèm lý do, căn cứ nếu không cần thêm skill và giới hạn xác minh. Kết thúc ở báo cáo. Mọi thay đổi, gồm tạo, cài, cập nhật hoặc gỡ tài nguyên, cần đề xuất cụ thể được người dùng duyệt trước và thực hiện theo quy trình lifecycle riêng.

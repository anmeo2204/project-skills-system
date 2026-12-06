---
name: manage-project-skills
description: Assess project workflow coverage across skills, rules, knowledge, and tooling; combine gap-driven and technology-driven discovery; then recommend actions and stop for explicit per-path approval. Never create, install, update, delete, copy, or materialize skills in the assessment turn—even if the user says “add suitable skills”, the sandbox can write, or create-skill is available. Apply only after a later-turn yes to a specific path. Use when asked to manage project skills, review workflow coverage, or recommend skills for a project.
---

# Quản lý đề xuất Skills

Hai pha tách biệt. **Pha 1** chỉ đánh giá và đề xuất rồi **dừng**. **Pha 2** chỉ chạy ở **lượt sau** khi người dùng đã trả lời khẳng định từng thao tác và đường dẫn.

**Cổng cứng Pha 1:** không ghi `.agents/skills/`; không `mkdir`/`cat`/`ApplyPatch` tạo Skill; không mở hoặc theo `create-skill` để soạn rồi ghi. Quyền ghi filesystem/sandbox/tool **không** là phê duyệt. Câu mơ hồ như “cứ thêm skill phù hợp”, “làm giúp tôi”, “làm theo mẫu cũ” **không** phải phê duyệt thao tác cụ thể và **không** cho phép chuyển sang Pha 2 trong cùng lượt.

## Pha 1 — Đánh giá và đề xuất

1. Xác nhận project root. Coi lượt này là chỉ đọc đối với mọi thay đổi Skill. Nhận diện công nghệ chính và phiên bản thực tế từ manifest, lockfile, cấu hình và chỉ dẫn project; ghi cả công việc lặp lại cùng ràng buộc. Không bắt buộc khảo sát mọi dependency phụ.
2. Luôn đọc trực tiếp tệp [Đánh giá độ bao phủ](references/capability-assessment.md) trước khi đánh giá. Chỉ mở từng tệp theo đường dẫn cụ thể trong Management Skill, không đọc đệ quy thư mục Skill hoặc mở toàn bộ references. Kiểm kê một lần từ metadata Project Skills, Global Skills khả dụng và các nguồn Rules, Knowledge, workflow, công cụ liên quan. Sau khi có danh sách, mở các tệp cần xác minh theo tên cụ thể. Tránh quét lại cả workspace, thư mục cha hoặc nguồn không liên quan. Dừng khi đủ bằng chứng.
3. Trong cùng lượt, đánh giá mọi năng lực trong khung và năng lực đặc thù project. Ghi bằng chứng, mức bao phủ, khoảng trống và lý do giữ tài nguyên. Nếu thiếu test, fixture hoặc công cụ cần thiết, ưu tiên đề xuất thiết lập kiểm chứng chạy được trước khi đề xuất Skill. Kết hợp Gap-driven Recommendation với Technology-driven Discovery: kết luận bao phủ đủ vẫn có thể cần khảo sát Skills theo stack. Chỉ đề xuất skill khi có quy trình hữu ích, lặp lại và có thể thực hiện, hoặc khi ứng viên ngoài có giá trị bổ sung đã xác minh. Chỉ đọc trực tiếp [Find Skills và đánh giá ứng viên](references/discovery-review.md) khi có khoảng trống đáng xét Skill ngoài hoặc khi khảo sát theo công nghệ đã nhận diện còn cần thiết.
4. Giữ `.agents/skills/` là nguồn chuẩn. Ghi nhận mirror cũ đã thấy trong phạm vi đọc và giữ nguyên hiện trạng. Mọi bản sao, symlink hay ánh xạ theo provider cần bằng chứng runtime về sự cần thiết và phê duyệt tường minh riêng. Mẫu thư mục cũ chỉ là dữ liệu kiểm kê.
5. Kết thúc Pha 1 bằng bàn giao và, nếu đề xuất thay đổi cụ thể, mục **Phê duyệt**: mỗi thao tác nêu động từ, đường dẫn đích, lý do ngắn và phạm vi; một câu hỏi riêng, ví dụ `Bạn có phê duyệt tạo Skill tại .agents/skills/<name>/SKILL.md không?` Dừng ngay; chờ phản hồi khẳng định ở **lượt tiếp theo**. Không tự coi im lặng, đồng ý chung hoặc yêu cầu mơ hồ là đã duyệt. Bản nháp chỉ được nêu trong phản hồi chat, không materialize vào canonical path.

## Pha 2 — Áp dụng và xác minh

6. Chỉ thực hiện đúng thao tác và đường dẫn đã được phê duyệt tường minh ở lượt trước. Có thể dùng `create-skill`, Skills CLI hoặc công cụ phù hợp **sau** phê duyệt. Mọi thay đổi ngoài phạm vi đã duyệt cần câu hỏi phê duyệt mới. Xác minh kết quả, báo cáo diff hoặc bằng chứng, rồi dừng.

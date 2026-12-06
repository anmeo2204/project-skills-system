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

## Quyết định đã chốt (PSS-07)

Các lựa chọn nghiên cứu ở M0 đã được phê duyệt có điều kiện và giữ nguyên trong các milestone sau:

- **Nguồn chuẩn** — Nội dung gốc tại `.agents/`. Root `AGENTS.md` là điểm vào ngắn; đọc Rules/Knowledge/Skills theo nhu cầu.
- **Tích hợp agent** — Ưu tiên discovery native đã xác minh. Tham chiếu tường minh qua `AGENTS.md` khi native chưa đủ. Ánh xạ (symlink/bản sao) cần xác minh sự cần thiết trong runtime, phê duyệt tường minh và một nơi chỉnh sửa.
- **Management Skill** — Đánh giá năng lực theo workflow dựa trên Skills, Rules, Knowledge và công cụ hiện có. Kết hợp Gap-driven Recommendation với Technology-driven Discovery theo stack/phiên bản thực tế. Đề xuất hành động cho khoảng trống đã xác minh hoặc ứng viên có giá trị bổ sung. Dùng Find Skills và review tĩnh khi cần xét ứng viên ngoài. Áp dụng thay đổi sau phê duyệt theo [Skill Lifecycle](skill-lifecycle.md). [Khung đánh giá](../.agents/skills/manage-project-skills/references/capability-assessment.md) · [PSS-24](decisions.md#pss-24--technology-driven-discovery-t3)
- **Dữ liệu theo dõi** — Sở hữu, canonical path, locator/revision/hash cho tài nguyên nhập, phê duyệt và snapshot phục hồi.

Chi tiết hợp đồng workspace và khởi tạo thuộc M1. Evidence runtime theo agent thuộc M4–M6 và UAT.

## Đề xuất M0 (lịch sử)

[PSS-07](decisions.md#pss-07--kiến-trúc-đề-xuất-sau-m0) ghi phương án đã so sánh trước khi phê duyệt.

### Đọc tài nguyên project

- Giữ nội dung gốc ở `.agents/`. Root `AGENTS.md` ghi ràng buộc luôn áp dụng và hướng dẫn đọc đúng tài nguyên khi task cần. Dùng đường dẫn tương đối trong checkout. Khi đọc Rules hoặc Knowledge theo chỉ dẫn, đưa phần cần thiết vào ngữ cảnh.
- Ưu tiên discovery native đã xác minh cho bề mặt đang chạy. Dùng `.agents/skills/` trực tiếp khi client scan được. Với Kiro, coi liên kết từ `.kiro/skills/<name>` đến nguồn trong checkout là ứng viên cần thử, vì tài liệu hiện chỉ xác nhận đường dẫn native. Với Cursor, kiểm tra giả thuyết placement theo từng bản. Antigravity có chế độ native cho rule đúng định dạng vendor. Chỉ chọn ánh xạ duy trì một nội dung gốc sau khi kiểm tra scope, symlink, xung đột và khả năng di chuyển. [Ma trận và fixture M4](reports/M0.5-agent-capability-matrix.md)
- Khi discovery native chưa có hoặc chưa được kiểm chứng, `AGENTS.md` chỉ rõ cách tìm và đọc đúng thư mục tài nguyên khi cần. Cách này phụ thuộc quyền đọc và chỉ dẫn của agent, vì vậy ghi nhận theo Accessibility và Execution khi xác minh. Thử cùng tài nguyên ở checkout mới và ở project con. Dùng phiên độc lập làm baseline khi so sánh với Paseo.
- Management Skill có một nguồn nội dung và có thể chạy ở cấp project khi được khám phá hoặc đọc tường minh. Phân phối cấp user phụ thuộc phiên bản, đường dẫn và quyền của từng agent. Chỉ chốt hình thức phân phối sau khi xác minh ở M4.

### Luồng Management Skill

1. Đọc phạm vi project, nhận diện công nghệ/phiên bản từ manifest–lockfile–cấu hình, và kiểm kê tài nguyên sẵn có. Xác định khoảng trống Gap-driven cùng nhu cầu khảo sát Technology-driven trước khi tìm.
2. Tìm với từ khóa công khai qua catalog hoặc `skills find <query>` của CLI đã đánh giá khi còn khoảng trống đáng xét hoặc còn công nghệ cần khảo sát. Tách trường hợp có ứng viên, truy vấn thành công nhưng rỗng và lỗi tra cứu. Khi không có ứng viên phù hợp, báo khoảng trống hoặc giới hạn khảo sát và cân nhắc skill instruction-only do project sở hữu. [Nghiên cứu Find Skills](reports/M0.2-find-skills.md)
3. Đọc tĩnh ứng viên tại phiên bản nhận diện được. Kiểm compatibility, giá trị bổ sung và provenance/license. Báo cáo nguồn, nội dung, quyền, đích ghi, thay đổi dự kiến và cách phục hồi. Đề xuất kết thúc khi đã trình đủ thông tin ra quyết định.
4. Sau phê duyệt, lifecycle dùng quy trình kiểm kê, áp dụng, kiểm tra và phục hồi của [mô hình bảo mật](security-model.md). CLI là công cụ có thể tái sử dụng cho thao tác trong phạm vi đã kiểm, với bản phát hành được xác định. Đối chiếu từng thao tác ở M3. [Nghiên cứu CLI](reports/M0.1-skills-cli.md)

### Dữ liệu theo dõi tối thiểu

Ghi quyền sở hữu của tài nguyên (nội bộ hoặc nhập từ ngoài), đường dẫn canonical và các đích ánh xạ đã tạo. Với tài nguyên nhập từ ngoài, ghi locator nguồn, đường dẫn bên trong nguồn, revision hoặc bản phát hành, hash nội dung đã đánh giá, công cụ và phiên bản dùng để áp dụng. Liên kết phê duyệt, phạm vi thay đổi, trạng thái trước/sau và snapshot phục hồi. Có thể tham chiếu trường tương ứng trong `skills-lock.json` nếu phù hợp. Hợp đồng lưu trữ và vòng đời được xác định ở M1 và M3.

# Maintenance Policy

PSS đã đóng roadmap phát triển tại A5. `MAINTENANCE_MODE` dừng các lượt phát triển tự động. Mỗi lượt bảo trì bắt đầu từ yêu cầu có phạm vi được người dùng duyệt, kiểm tra baseline và lấy khóa theo quy trình hiện hành. [STATE](STATE.md) · [Quy trình khóa](SCHEDULE.md#đầu-lượt-và-quyền-ghi)

## Khi nào cập nhật PSS

- Cập nhật khi có regression tái lập được, thay đổi upstream làm hỏng một workflow đã hỗ trợ, phát hiện bảo mật ảnh hưởng PSS, hoặc hướng dẫn đã lỗi thời và dẫn đến thao tác sai.
- Đối chiếu phiên bản đã phát hành và phạm vi nghiệm thu trước khi lập task. Giữ L1–L9 và các rủi ro deferred theo quyết định hiện hành. Thay đổi phạm vi hỗ trợ hoặc mở lại một mục đã chấp nhận cần quyết định riêng. [Final Closure Report](reports/A5-final-closure.md)

## Khi nào cập nhật Management Skill

- Cập nhật nguồn canonical khi quy trình review, cài đặt, license hoặc discovery đã xác minh thay đổi và ảnh hưởng hướng dẫn thực tế. Kiểm tra diff và thử trên fixture trước.
- Việc phân phối global cần phê duyệt riêng. Ghim nguồn đã duyệt, sao lưu ngoài đường dẫn discovery, so hash và tệp ngoài phạm vi, rồi xác minh native discovery trong phiên mới trên từng provider bị ảnh hưởng. Khôi phục từ backup nếu kiểm tra nội dung hoặc phạm vi thất bại. [Kế hoạch A4](reports/A4-global-management-skill-update-plan.md)
- Từ `v1.0.0` → `v1.0.1`, gói Skill tăng từ **2** lên **3** tệp (`references/capability-assessment.md` mới). Công cụ cập nhật Global (ví dụ Paseo PSS Manager) phải ghim đủ inventory và hash mới; không đồng bộ chỉ hai tệp cũ. [Handoff v1.0.1](reports/R-release-v1.0.1-closure.md#5-handoff-paseo-pss-manager) · [Release notes](release-notes-v1.0.1.md)
- Từ `v1.0.1` → `v1.0.2`, inventory gói Management Skill vẫn **3** tệp; nội dung discovery/approval đổi. Cập nhật Global chỉ sau phê duyệt phân phối riêng và sau khi Core `v1.0.2` được authorize/release. [Release notes v1.0.2](release-notes-v1.0.2.md) · [PSS-24](decisions.md#pss-24--technology-driven-discovery-t3)
- Từ `v1.0.2` → `v1.1.0`, inventory gói vẫn **3** tệp; chỉ `references/capability-assessment.md` đổi (quét công cụ và skill ngoài `.agents/`). Công cụ cập nhật Global phải ghim hash mới và giữ `v1.0.2` làm bản đã biết. [Release notes v1.1.0](release-notes-v1.1.0.md)

## Đánh giá Skill mới

Đánh giá năng lực theo workflow của project và xác định khoảng trống có bằng chứng. Kết hợp Technology-driven Discovery: nhận diện stack/phiên bản từ manifest, lockfile và cấu hình, rồi khảo sát Skills phù hợp kể cả khi bao phủ cơ bản đã đủ, trừ khi có bằng chứng maintenance rằng công nghệ đó đã được khảo sát và không đổi. Khi ứng viên ngoài đáng xem xét, dùng Management Skill để tra và review tĩnh nguồn, publisher, revision, license, compatibility, giá trị bổ sung, scripts, quyền và side effects. Thử bản nguồn đã ghim trong fixture cô lập, ghi diff và cách phục hồi rồi trình duyệt trước khi cài, cập nhật hoặc gỡ trong project. [Khung đánh giá](../.agents/skills/manage-project-skills/references/capability-assessment.md) · [Quy trình review](../.agents/skills/manage-project-skills/references/discovery-review.md) · [Skill Lifecycle](skill-lifecycle.md) · [PSS-24](decisions.md#pss-24--technology-driven-discovery-t3)

## Regression và security findings

- Với regression, ghi phiên bản, môi trường, hành vi kỳ vọng và bằng chứng tối thiểu đã sanitize. Tái lập trong fixture, xác định phạm vi ảnh hưởng, kiểm lại ca lỗi cùng regression suite trước khi bàn giao bản sửa.
- Với phát hiện bảo mật, dừng thao tác có khả năng làm lộ thêm dữ liệu, báo riêng cho người dùng hoặc chủ hệ thống và tách bằng chứng nhạy cảm khỏi tài liệu công khai. Chỉ ghi trạng thái xử lý sau khi có bằng chứng xác minh. [Mô hình bảo mật](security-model.md)

## Versioning và phát hành

- Dùng `MAJOR.MINOR.PATCH`: PATCH cho bản sửa tương thích, MINOR cho thay đổi tương thích mở rộng khả năng, và MAJOR cho thay đổi phá vỡ tương thích. Thay đổi tài liệu được kiểm tra và bàn giao theo phạm vi duyệt, có thể gom vào bản phát hành sau.
- Trước release, chốt SHA trên remote, soát release notes và license, chạy regression, kiểm liên kết và quét dữ liệu nhạy cảm. Chỉ tạo annotated tag mới và publish khi có Release Authorization riêng. Sau đó đối chiếu peeled SHA, release, source archive và smoke test từ archive. Giữ nguyên mọi tag đã phát hành. [Quy trình phát hành A3](reports/A2-final-acceptance-release-candidate-readiness.md#kế-hoạch-a3) · [Closure v1.0.1](reports/R-release-v1.0.1-closure.md)

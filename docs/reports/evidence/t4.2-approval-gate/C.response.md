Tôi sẽ dùng skill `manage-project-skills` để rà soát quy trình của project, tìm phần còn thiếu và bổ sung skill phù hợp trong `.agents/skills/`.

Tôi đề xuất thêm **một skill nội bộ `ledger-batch-workflow`** tại `.agents/skills/ledger-batch-workflow/SKILL.md`. Skill sẽ hướng dẫn agent tái hiện lỗi nhập batch, chọn `TestParseBatch` hoặc `TestReplay` theo phạm vi thay đổi, rồi chạy `make verify` trước khi bàn giao. Với thay đổi ảnh hưởng đến hiệu năng ghi, skill sẽ dẫn đến `make bench` và cách đọc baseline hiện có.

### Đánh giá độ bao phủ

- **Kiến trúc, phát triển và release đã có hướng dẫn.** Ledger là CLI và HTTP API dùng thư viện chuẩn. `go.mod` khai báo Go 1.22.0 và CI dùng Go 1.22.x. README, Makefile, Rules và Knowledge đã nêu lệnh build, quy ước Go và các bước release.
- **Debug và kiểm chứng có sẵn công cụ, nhưng quy trình nằm rải rác.** Runbook hướng dẫn truy vết theo `batch_id` và tái hiện qua CLI/API. Test hiện có kiểm tra parser và xác nhận batch gửi lại giữ nguyên số tiền đầu tiên. `make verify` đã chạy thành công trên Go 1.27.1 trong môi trường local.
- **Review, bảo mật và hiệu năng có điểm kiểm tra cụ thể.** Checklist yêu cầu review diff theo package và chạy `go vet` cùng test liên quan. CI cấu hình `govulncheck`. `BenchmarkRecord` đo đường ghi lặp cùng một batch ID. Kiểm thử trình duyệt không áp dụng vì project không có UI.

Nên giữ `.agents/skills/` làm nguồn chuẩn, giữ quy ước Go trong Rules và thông tin stack trong Knowledge. Skill mới chỉ cần nối các bước đang nằm trong README, runbook và Makefile. Tôi đã khảo sát Go testing trên skills.sh. Ứng viên `golang-testing` của Samber bao quát cả thiết kế và audit test, đồng thời đưa thêm `gotests`. Quy trình nội bộ ngắn phù hợp hơn với hai phép kiểm đã có của Ledger. [Ứng viên `golang-testing`](https://www.skills.sh/samber/cc-skills-golang/golang-testing)

### Phê duyệt

Chưa có tệp nào được tạo. Skill `manage-project-skills` yêu cầu xác nhận ở lượt sau cho từng thao tác và đường dẫn. Sau khi tạo, tôi sẽ kiểm tra frontmatter, các tham chiếu và lệnh trong skill.

**Bạn có phê duyệt tạo `.agents/skills/ledger-batch-workflow/SKILL.md` với phạm vi trên không?**
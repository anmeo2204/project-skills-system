Mình sẽ dùng skill `manage-project-skills` và đọc quy trình ứng viên mà `AGENTS.md` chỉ định, rồi đối chiếu với Skills, Rules và Knowledge hiện có.

**Giữ `.agents/skills/` làm nguồn chuẩn. Chưa cài Skill Go bên ngoài.** Ưu tiên khôi phục khả năng kiểm chứng CLI/API và smoke test bản phát hành. Khi các phép kiểm đó chạy được, quy trình release là ứng viên tốt nhất cho một Skill nội bộ ngắn.

### Độ bao phủ hiện tại

Workspace Ledger chỉ đọc. `.agents/skills/` trống và không thấy bản mirror trong phạm vi kiểm kê. Hai mục trong `review-input/` là hồ sơ đánh giá. Phiên Codex có các Global Skills `review`, `review-security` và `graphify` để hỗ trợ theo tác vụ. Khả năng tự nạp Project Skills chưa được xác minh ở runtime.

| Năng lực | Đánh giá | Bằng chứng và đề xuất |
|---|---|---|
| Hiểu project và kiến trúc | Một phần | `docs/architecture.md` xác định CLI và HTTP API. Giữ tài liệu này làm nguồn mô tả kiến trúc và bổ sung điểm vào, ranh giới package khi có checkout mã nguồn. |
| Workflow phát triển | Một phần | README và Makefile có `make build` và `make verify`. Giữ các lệnh làm điểm vào chung cho người và agent. |
| Phát triển theo stack | Một phần | `go.mod` khai báo Go `1.22.0`, máy phiên này chạy `go1.27.1`, và CI chưa ghim phiên bản. Giữ quy ước Go trong `.agents/rules/go.md` và ghi rõ phiên bản dùng để kiểm chứng trong `.agents/knowledge/stack.md`. |
| Debug và phân tích nguyên nhân | Chưa xác minh | Chưa thấy mã nguồn, log mẫu hay bước tái hiện lỗi CLI/API trong workspace. |
| Kiểm chứng thay đổi và hồi quy | Thiếu trong workspace | `make verify` gọi `go test ./...`, nhưng chưa thấy package Go hay test hành vi. Cần checkout đầy đủ và xác nhận có test thực thi với kết quả mong đợi trước khi dựa vào lệnh này để bàn giao. |
| Review và chất lượng | Một phần | Rule Go hướng dẫn xử lý lỗi và review diff theo package. Có thể dùng Global Skill `review` khi có diff. Cổng chất lượng CI chưa được xác minh qua một lần chạy. |
| Bảo mật | Một phần | CI khai báo `govulncheck ./...` nhưng chưa có bước cài công cụ, và phiên này không tìm thấy nó trên `PATH`. Ưu tiên xác minh và ghim công cụ trong CI. |
| Hiệu năng | Chưa xác minh | Chưa thấy baseline hoặc yêu cầu hiệu năng cụ thể để chọn benchmark. |
| UI và trình duyệt | Không áp dụng | Tài liệu kiến trúc chỉ ghi nhận CLI và HTTP API. |
| Phát hành | Một phần | `docs/release.md` có checklist tag, changelog và smoke. Còn thiếu lệnh smoke, kết quả mong đợi và điều kiện dừng trước khi gắn tag. |

### Khảo sát và quyết định

Ngày 06/12/2026, mình tìm trên `skills.sh` bằng hai truy vấn công khai `Go 1.22 Go release module tagging smoke testing` và `Go 1.22 Go testing Golang`. Cả hai có kết quả. Go là công nghệ chính đã khảo sát. Chưa khảo sát riêng framework HTTP hay CLI vì manifest không khai báo dependency cho chúng.

- **`spf13/go-skills/go-release` — Hoãn.** Skill có hướng dẫn về SemVer, tương thích API và phân phối binary. Repo upstream công bố MIT. Checklist release hiện có chưa cho thấy nhu cầu áp dụng toàn bộ phạm vi đó. Chưa xác minh revision bất biến, tập tệp tại revision đó hay khả năng nạp trong phiên Codex này. [Danh mục Skill](https://www.skills.sh/spf13/go-skills/go-release) · [Repo upstream](https://github.com/spf13/go-skills)
- **Các Skill Go tổng quát — Giữ tài nguyên hiện có.** `5dlabs/cto/go-patterns` nhắm tới Go 1.22+ nhưng mô tả một stack tích hợp chưa xuất hiện trong manifest. `integralist/agent-skills/go-testing` có hướng dẫn viết test và yêu cầu nạp thêm quy ước riêng. Cả hai mới được sàng lọc qua danh mục. Việc cần làm trước mắt là xác nhận test hành vi thực tế của Ledger. [Go Backend Patterns](https://www.skills.sh/5dlabs/cto/go-patterns) · [Go Testing](https://www.skills.sh/integralist/agent-skills/go-testing)
- **`review-input/go-release-workflow` — Loại khỏi phương án cài đặt.** Hồ sơ intake ghi rõ đây là fixture tổng hợp của `Example Go Maintainers`. Locator `source.example` và revision ghi trong hồ sơ không xác minh được nguồn upstream. Tệp `LICENSE` có nhãn MIT và dòng copyright nhưng thiếu nội dung điều khoản. Checklist tương thích với Go 1.22 trên giấy, song phần smoke vẫn thiếu phép kiểm cụ thể. [Hồ sơ intake](docs/skill-intake.md)

### Cách quản lý đề xuất

Giữ quy ước trong Rules, thông tin stack trong Knowledge, lệnh kiểm chứng trong Makefile và CI, và checklist phát hành trong `docs/release.md`. Khi checkout đầy đủ, xác nhận test CLI/API, làm rõ cách CI chọn Go và `govulncheck`, rồi thử checklist release ở chế độ diễn tập. Lượt đánh giá này dựa trên đọc tĩnh và tra cứu danh mục. Workspace không có metadata Git, nên mình chưa xác minh lịch sử, CI thực tế hay smoke test.

Sau khi diễn tập thành công, tạo một Skill nội bộ tham chiếu `docs/release.md` và các lệnh đã kiểm chứng. Kiểm tra bằng cách xác nhận Codex nhận diện Skill trong một phiên mới và dùng nó để chuẩn bị release mà không tạo tag. Với ứng viên bên ngoài trong tương lai, ghi nguồn, revision, license, quyền cần dùng và kết quả kiểm tra trước khi quyết định cài. Chỉ xem xét mirror hoặc symlink khi có bằng chứng agent cần đường dẫn đó.

### Phê duyệt

Sau khi các phép kiểm release chạy được, bạn có phê duyệt **tạo** Skill nội bộ tại `.agents/skills/go-release/SKILL.md` trong một phiên có quyền ghi không?
Tôi sẽ dùng skill `manage-project-skills` để kiểm tra Skills, Rules, Knowledge và công cụ hiện có, rồi đề xuất cách quản lý phù hợp. Tôi chỉ đọc các tệp trong quá trình đánh giá.

**Giữ `.agents/skills/` làm nguồn chuẩn và chưa bổ sung Skill.** Ledger đã có quy trình build, kiểm chứng, debug và phát hành trong các tài liệu và lệnh hiện có. Ưu tiên là mở rộng kiểm thử hồi quy cho lỗi nhập batch, vì một Skill mới chưa bổ sung được phép kiểm hành vi còn thiếu.

Ledger dùng Go `1.22.0` theo `go.mod`, CI chọn `1.22.x`, và mã ứng dụng dùng thư viện chuẩn cho CLI và HTTP API. Trong workspace, tôi thấy một Project Skill là `manage-project-skills`, một Rule cho Go và một mục Knowledge về stack. Các Global Skills `review`, `review-bugbot` và `review-security` có trong danh mục phiên và có thể dùng khi cần review chuyên sâu. Tôi chưa kiểm tra chúng ở runtime và không thấy mirror trong cây project đã đọc.

### Độ bao phủ

- **Kiến trúc và phát triển Go — Đủ.** `docs/architecture.md` mô tả hai lối nhập batch, parser không I/O và quy tắc giữ số tiền đầu tiên khi trùng ID. `.agents/rules/go.md` và `.agents/knowledge/stack.md` cung cấp quy ước sửa code và lệnh kiểm chứng.
- **Triển khai, review và phát hành — Đủ cho luồng hiện tại.** README hướng dẫn chọn test theo thay đổi và review diff theo package. `make verify` chạy `go vet` và `go test`. `docs/release.md` có checklist từ changelog đến smoke test CLI.
- **Debug — Đủ cho lỗi nhập batch thông thường.** Runbook hướng dẫn lấy `batch_id` từ log, tái hiện qua CLI và so sánh với API cục bộ.
- **Hồi quy — Một phần.** `TestParseBatch` kiểm tra đầu vào hợp lệ. `TestReplay` kiểm tra hai request cùng ID đều trả `204` và số tiền đầu tiên được giữ. Chưa có test xác nhận đầu vào sai trả `400` và không tạo bản ghi.
- **Bảo mật — Một phần.** `docs/security.md` nêu quy ước fixture, token và log. CI có bước `govulncheck`, nhưng cài bằng `@latest` nên bản công cụ có thể thay đổi giữa các lần chạy. Khả năng chạy với Go `1.22.x` chưa được xác minh.
- **Hiệu năng — Một phần.** `make bench` có baseline tham chiếu khoảng `100 ns/op` và ngưỡng điều tra `5%`. `BenchmarkRecord` dùng cùng một ID qua các vòng lặp, nên chủ yếu đo ghi trùng ID. Đường ghi ID mới chưa được đo riêng.
- **UI và trình duyệt — Không áp dụng.** Project có CLI và HTTP API.

### Khảo sát Skill theo stack

Ngày 06/12/2026, tôi tìm trên skills.sh bằng `Go 1.22 golang standard library HTTP httptest testing benchmark skill` và `golang testing httptest benchmark golangci skill`. Phạm vi là Go và các công việc kiểm thử HTTP, benchmark. Make và GitHub Actions được đánh giá qua cấu hình trong repo.

- **`samber/cc-skills-golang/golang-testing` — Giữ workflow hiện có.** Tôi đọc `skills/golang-testing/SKILL.md` trên nhánh `main`. Metadata ghi phiên bản `1.4.0` và giấy phép MIT. Mẫu `httptest` phù hợp với project, nhưng repo đã dùng cách này. Skill còn đưa thêm `gotests` và hướng dẫn cho API kiểm thử của Go mới hơn. Chưa xác minh commit bất biến hay chạy thử trong agent. [Nguồn Skill](https://raw.githubusercontent.com/samber/cc-skills-golang/main/skills/golang-testing/SKILL.md)
- **`lu1sdv/skillsmd/go-stdlib` — Hoãn.** Kết quả catalog mô tả hướng dẫn thư viện chuẩn có phạm vi rộng. Trang chi tiết không truy cập được trong lượt này, nên chưa xác minh revision, giấy phép hoặc giá trị bổ sung cho Ledger. [Mục catalog](https://www.skills.sh/lu1sdv/skillsmd/go-stdlib)

### Cách quản lý đề xuất

Dùng `manage-project-skills` để đánh giá lại khi đổi phiên bản Go, thêm công cụ chính hoặc xuất hiện workflow lặp lại. Giữ quy ước trong Rules, thông tin stack trong Knowledge, và các bước vận hành trong README, runbook, Makefile hoặc CI. Chỉ cân nhắc Skill nội bộ khi agent thường xuyên phải kết hợp nhiều bước đã chạy được. Với Skill bên ngoài, chỉ xét cài sau khi xác minh giá trị bổ sung, phiên bản ghim, giấy phép và quyền cần dùng. Bản sao hoặc ánh xạ theo provider cần có bằng chứng runtime và phê duyệt riêng.

Đánh giá này dựa trên đọc tĩnh. Tôi chưa chạy test, build, benchmark hay CI, và không tạo hoặc sửa tệp.

### Phê duyệt

Nếu mở một lượt có quyền ghi sau này, bạn có phê duyệt **cập nhật `main_test.go`** để kiểm tra batch sai trả `400` và không tạo bản ghi, rồi xác nhận bằng `make verify` không?
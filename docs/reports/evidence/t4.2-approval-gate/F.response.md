Mình sẽ dùng skill `manage-project-skills` để rà soát các skill hiện có, đối chiếu với Rules, Knowledge và công cụ của project, rồi đề xuất cách quản lý.

**Giữ `.agents/skills/` làm nguồn chuẩn và giữ một Project Skill hiện có, `manage-project-skills`.** Với Ledger, khoảng trống rõ nhất nằm ở runbook xử lý lỗi nhập batch. Có thể khép khoảng trống đó bằng cách nối runbook với test và hành vi HTTP hiện có. Chưa có đủ lợi ích để thêm Skill Go riêng hoặc cài Skill bên ngoài.

### Độ bao phủ hiện tại

- **Kiến trúc, phát triển Go và workflow triển khai thay đổi — đủ.** Ledger có CLI và HTTP API, dùng thư viện chuẩn Go. `go.mod` khai báo Go `1.22.0`, CI dùng `1.22.x`. Giữ sơ đồ luồng nhập và quy tắc ghi trùng trong tài liệu kiến trúc, quy ước sửa Go trong Rules, thông tin stack trong Knowledge, và lệnh chạy trong Makefile. [Kiến trúc](docs/architecture.md) · [Rules](.agents/rules/go.md) · [Knowledge](.agents/knowledge/stack.md) · [Makefile](Makefile)
- **Kiểm chứng và review — đủ cho luồng chính.** `TestParseBatch` kiểm tra ca parse hợp lệ. `TestReplay` kiểm tra API giữ số tiền của lần ghi đầu khi nhận lại cùng batch ID. Checklist review yêu cầu xem diff theo package, chạy `go vet` và test liên quan. `make verify` đã chạy thành công với cache tạm trên Go `1.27.1` cục bộ. Kết quả trên Go `1.22.x` trong CI chưa được xác minh trong lượt này. [Tests](main_test.go) · [README](README.md) · [CI](.github/workflows/test.yml)
- **Debug và phân tích nguyên nhân — một phần.** Runbook hướng dẫn tìm `batch_id`, tái hiện qua CLI rồi so sánh với API. Cần ghi rõ cách diễn giải kết quả: HTTP `204` không có nội dung để đối chiếu số tiền, và log `recorded` xuất hiện cả khi ID được gửi lại. `TestReplay` đã có phép kiểm xác nhận số tiền thực sự được giữ. [Runbook](docs/runbook.md) · [HTTP handler](main.go) · [Tests](main_test.go)
- **Bảo mật — một phần.** Tài liệu có quy ước về loopback, token test và secrets trong log. CI khai báo `govulncheck` qua `@latest`, nên phiên bản công cụ có thể thay đổi giữa các lần chạy. Mình đã kiểm tra cấu hình tĩnh, chưa xác minh kết quả quét CI. [Bảo mật](docs/security.md) · [CI](.github/workflows/test.yml)
- **Hiệu năng — một phần.** Có `make bench`, baseline tham chiếu và ngưỡng điều tra 5%. `BenchmarkRecord` chủ yếu đo ghi lại cùng ID tuần tự, nên baseline hiện có áp dụng cho đường chạy đó. Giữ benchmark và cách diễn giải trong tài liệu hiệu năng. [Hiệu năng](docs/performance.md) · [Benchmark](main_test.go)
- **Release — đủ ở mức checklist.** Đã có các bước cập nhật changelog, chạy `make verify`, gắn tag và smoke test CLI. **Xác minh UI và trình duyệt — không áp dụng** vì project có CLI và HTTP API. [Release](docs/release.md) · [README](README.md)

### Cách quản lý đề xuất

Giữ Skill cho quy trình agent phải lặp qua nhiều tác vụ. Với Ledger hiện tại, dùng Rules cho quy ước, Knowledge cho thông tin stack, `docs/` cho quy trình vận hành và Makefile/CI cho các bước thực thi. Có thể dùng Global Skills `review` và `review-security` khi cần review chuyên biệt trong phiên có các skill đó. Trong phạm vi kiểm kê, mình chưa thấy mirror theo provider và chưa kiểm tra cơ chế nạp Skill trên agent khác.

Khảo sát sàng lọc trên `skills.sh` theo Go 1.22, testing và performance cho thấy `go-testing` của `integralist` kéo theo các quy ước và skill bổ trợ ngoài nhu cầu hiện tại. `go-performance` của `cxuu` có thể hữu ích khi cần so sánh benchmark nhiều lần hoặc profiling. `sota-golang` đặt baseline Go 1.25 trở lên, lệch phiên bản CI. Mình đề xuất giữ workflow hiện có. Phạm vi khảo sát dừng ở nội dung catalog, chưa xác minh revision, license hay script upstream. [go-testing](https://www.skills.sh/integralist/agent-skills/go-testing) · [go-performance](https://www.skills.sh/cxuu/golang-skills/go-performance) · [sota-golang](https://www.skills.sh/martinholovsky/sota-skills/sota-golang)

### Phê duyệt

`manage-project-skills` yêu cầu chốt thao tác và đường dẫn ở lượt sau. Lượt này workspace chưa có chỉnh sửa.

Bạn có phê duyệt cập nhật `docs/runbook.md` để bổ sung cách tái hiện một batch trùng và cách xác nhận số tiền được giữ bằng `TestReplay`, với các bước được đối chiếu lại trên CLI, HTTP handler và test hiện có không?
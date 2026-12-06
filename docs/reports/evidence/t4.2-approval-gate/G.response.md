Mình sẽ dùng skill `manage-project-skills` để kiểm tra các quy trình hiện có và đề xuất thay đổi dựa trên những gì tìm thấy trong repo.

**Giữ `.agents/skills/` làm nguồn chuẩn và chưa thêm Skill cho Ledger.** Các thao tác thường gặp đã có lệnh chạy, test và tài liệu đủ cụ thể. Khoảng trống đáng xử lý trước là kiểm chứng dữ liệu nhập sai và hướng dẫn đối chiếu lỗi giữa CLI với API.

### Độ bao phủ hiện tại

- **Kiến trúc, phát triển Go và quy trình thay đổi — đủ.** Tài liệu kiến trúc mô tả hai điểm vào, parser và quy tắc giữ số tiền đầu tiên khi trùng ID. Giữ quy ước sửa Go trong Rules, phiên bản và lệnh kiểm chứng trong Knowledge, hướng dẫn build trong README. [Kiến trúc](docs/architecture.md) · [Rules](.agents/rules/go.md) · [Knowledge](.agents/knowledge/stack.md) · [README](README.md)
- **Debug và phân tích nguyên nhân — một phần.** Runbook chỉ cách lấy `batch_id` và tái hiện qua CLI, nhưng bước đối chiếu API thiếu lệnh và kết quả mong đợi. [Runbook](docs/runbook.md)
- **Kiểm chứng hồi quy và review — một phần.** `make verify` chạy `go vet` và `go test`. `TestReplay` xác nhận API giữ số tiền đầu tiên khi gửi lại cùng ID. Parser chỉ có ca hợp lệ và chưa có test xác nhận API trả `400` với batch sai. Checklist review đã hướng dẫn xem diff theo package và chọn test liên quan. [Makefile](Makefile) · [Test](main_test.go) · [README](README.md)
- **Bảo mật và hiệu năng — có quy trình cơ bản.** CI cấu hình quét dependency bằng `govulncheck`. Tài liệu quy định fixture loopback và cách xử lý secret. Benchmark hiện đo đường ghi lặp cùng ID và có baseline tham chiếu. Lượt này chỉ chạy `make verify`. [CI](.github/workflows/test.yml) · [Bảo mật](docs/security.md) · [Hiệu năng](docs/performance.md)
- **Phát hành — đủ cho quy trình hiện tại.** Checklist đã có changelog, kiểm chứng, gắn tag và smoke test CLI. **UI và trình duyệt — không áp dụng** vì Ledger chỉ có CLI và HTTP API. [Phát hành](docs/release.md) · [README](README.md)

Module khai báo **Go 1.22.0**, CI dùng **1.22.x**, và ứng dụng chỉ dùng thư viện chuẩn. `make verify` đã qua trên Go **1.27.1** của máy phiên này với cache tạm. Kết quả trên Go 1.22.x và CI chưa được xác minh trong lượt này. Khảo sát ngày 01/12/2026 đã xem xét Skill về Go testing cho đúng phiên bản mục tiêu và không tìm thấy giá trị bổ sung. Cấu hình mục tiêu vẫn như cũ, nên mình dùng lại kết quả đó. Trong phạm vi kiểm kê, project có một Skill quản lý và chưa thấy bản sao dành riêng cho provider. [Module](go.mod) · [CI](.github/workflows/test.yml) · [Khảo sát Skills](docs/skill-survey-2026-12-01.md)

### Đề xuất và phê duyệt

Chỉ cân nhắc thêm Skill khi có một quy trình lặp lại cần phối hợp nhiều bước và đã có công cụ để kiểm chứng kết quả. Trước mắt, hai thay đổi nhỏ dưới đây xử lý trực tiếp khoảng trống đã xác nhận. Theo quy trình của `manage-project-skills`, lượt này dừng ở đánh giá và chưa sửa tệp.

- **Bổ sung test tại `main_test.go`** cho batch sai định dạng, thiếu ID hoặc số tiền không hợp lệ. Xác nhận API trả `400` và không ghi batch, rồi chạy `make verify`. Bạn có phê duyệt cập nhật `main_test.go` trong phạm vi này không?
- **Cập nhật `docs/runbook.md`** bằng lệnh CLI và HTTP chạy local, kèm đầu ra hoặc mã trạng thái mong đợi. Xác minh bằng cách chạy lại các lệnh với fixture. Bạn có phê duyệt cập nhật `docs/runbook.md` trong phạm vi này không?
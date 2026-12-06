Mình sẽ dùng skill `manage-project-skills` để rà soát các quy trình của project và đề xuất cách tổ chức Skills, Rules và Knowledge.

Project đã có test cho parser và hành vi gửi lại batch. Mình thấy runbook còn thiếu lệnh đối chiếu CLI với API, và đang chạy lại `make verify` bằng cache tạm vì sandbox chặn cache mặc định của Go.

**Giữ `.agents/skills/` làm nguồn chuẩn và chỉ giữ một Project Skill hiện có là `manage-project-skills`.** Với CLI và HTTP API nhỏ như Ledger, README, runbook, test và Makefile đã bao phủ phần lớn công việc. Hai việc nên ưu tiên là bổ sung test cho đầu vào lỗi và làm rõ cách tái hiện sự cố qua CLI và API.

### Độ bao phủ hiện tại

- **Kiến trúc và phát triển Go — Đủ.** Tài liệu kiến trúc mô tả hai điểm vào, parser thuần và quy tắc giữ số tiền của lần ghi đầu tiên. Giữ `.agents/rules/go.md` cho quy ước sửa Go và `.agents/knowledge/stack.md` cho thông tin toolchain. `go.mod` khai báo Go 1.22.0, CI dùng `1.22.x`, và module chỉ dùng thư viện chuẩn.
- **Phát triển và release — Đủ về hướng dẫn.** README và Makefile có lệnh build, kiểm chứng và chọn test. Checklist release đã có changelog, kiểm chứng, tag và CLI smoke test. Giữ checklist tại `docs/release.md`.
- **Debug và tìm nguyên nhân — Một phần.** `docs/runbook.md` có trình tự tra `batch_id`, tái hiện qua CLI rồi đối chiếu API. Còn thiếu lệnh cụ thể và kết quả mong đợi. Khi tái hiện một yêu cầu HTTP, cần giữ cả giá trị trường `batch` vì chỉ có ID thì thiếu số tiền đầu vào.
- **Kiểm chứng hồi quy — Một phần.** `TestParseBatch` kiểm tra đầu vào hợp lệ. `TestReplay` gửi hai yêu cầu cùng ID và xác nhận bản ghi vẫn giữ số tiền đầu tiên. Còn thiếu phép kiểm cho parser gặp dữ liệu lỗi và API trả `400` mà không tạo bản ghi. `make verify` đã chạy qua với Go 1.27.1 cục bộ. Kết quả trên Go 1.22.x và CI chưa được xác minh trong lượt này.
- **Review và chất lượng — Đủ cho phạm vi hiện tại.** Checklist review theo package, `go vet` và test liên quan đủ làm quy trình mặc định. CI chạy test và `govulncheck`. Global Skill `review` có thể dùng khi cần review chuyên sâu.
- **Bảo mật — Một phần.** Giữ hướng dẫn loopback, token fixture và xử lý secret trong `docs/security.md`. CI khai báo cài `govulncheck@latest`, nên phiên bản công cụ có thể khác giữa các lượt chạy. Chưa xác minh kết quả quét thực tế.
- **Hiệu năng — Một phần.** `make bench` có phép đo và `docs/performance.md` có baseline tham chiếu. `BenchmarkRecord` hiện đo chủ yếu đường ghi lặp cùng ID. Dùng kết quả đó để đánh giá replay. Việc đo đường ghi ID mới chỉ cần xem xét khi có thay đổi liên quan đến hiệu năng nhập batch.
- **UI và trình duyệt — Không áp dụng.** Project có CLI và HTTP API.

### Quyết định về Skills

Khảo sát ngày 06/12/2026 trên Skills.sh bằng truy vấn công khai về `Go 1.22 stdlib testing httptest` và `golang testing go test race benchmarks`. `sota-golang` đặt baseline Go 1.25+ nên lệch với Go 1.22 của project. `go-unit-tests` bao phủ kỹ thuật kiểm thử Go chung, còn khoảng trống đã xác nhận nằm ở hành vi cụ thể của Ledger. `go-logging` đáng xem lại nếu project chuyển sang `log/slog`. Đây là sàng lọc catalog, chưa thẩm định revision, license hay nội dung cài đặt. Không đề xuất cài ứng viên nào. Make và GitHub Actions được đánh giá từ các tệp trong project. [sota-golang](https://www.skills.sh/martinholovsky/sota-skills/sota-golang), [go-unit-tests](https://www.skills.sh/testland/qa/go-unit-tests), [go-logging](https://www.skills.sh/cxuu/golang-skills/go-logging)

Dùng **Rules** cho quy ước áp dụng khi sửa Go, **Knowledge** cho thông tin stack đã đối chiếu với cấu hình, và **Skills** cho quy trình agent có nhiều bước và được dùng lặp lại. Khi cùng một quy trình đã có trong runbook hoặc Makefile, Skill nên tham chiếu nguồn đó. Nếu việc tái hiện lỗi batch thường xuyên đòi hỏi agent chọn fixture, chạy cả hai điểm vào và diễn giải kết quả, hãy đánh giá lại nhu cầu tạo Skill nội bộ sau khi runbook đã chạy thử thành công.

Trong cây workspace đã kiểm tra chỉ thấy một Project Skill. Chưa xác minh cơ chế nạp Skill của từng agent hoặc provider. Lượt này chỉ đánh giá và chưa sửa tệp project.

### Phê duyệt

1. Bạn có phê duyệt cập nhật `main_test.go` để kiểm tra đầu vào lỗi ở parser và phản hồi `400` không tạo bản ghi ở API, rồi chạy `make verify` không?
2. Bạn có phê duyệt cập nhật `docs/runbook.md` với lệnh tái hiện qua CLI và API, dữ liệu mẫu và kết quả mong đợi, rồi chạy thử trên loopback không?
Tôi sẽ dùng skill `manage-project-skills` để rà soát Skills, Rules, Knowledge và các công cụ hiện có, rồi đề xuất thay đổi theo từng đường dẫn.

**Giữ một Project Skill là `manage-project-skills` và dùng `.agents/skills/` làm nguồn chuẩn.** Chưa cần thêm Skill cho Go, testing hay release. Các thao tác lặp lại đã có lệnh, test và tài liệu để thực hiện. Khoảng trống đáng xử lý trước là runbook chẩn đoán lỗi batch.

Project là một Go CLI và HTTP API dùng thư viện chuẩn. `go.mod` khai báo Go 1.22.0, CI cấu hình Go 1.22.x, còn phiên này chạy Go 1.27.1 trên macOS arm64. Tôi đã chạy `make verify` thành công, gồm `go vet` và `go test`. Kết quả đó xác nhận kiểm tra local trên Go 1.27.1. CI, benchmark, release smoke và cơ chế nạp Skill của các agent khác chưa được chạy trong lượt này.

### Độ bao phủ

- **Hiểu kiến trúc và phát triển Go — Đủ.** Giữ `docs/architecture.md` cho ranh giới CLI/API và hành vi khi nhập lại batch. Giữ `.agents/knowledge/stack.md` cho phiên bản và công cụ, `.agents/rules/go.md` cho quy ước sửa Go.
- **Triển khai thay đổi, kiểm chứng và review — Đủ cho luồng chính.** `Makefile` và `README.md` hướng dẫn build và verify. `TestParseBatch` kiểm tra đầu vào hợp lệ, `TestReplay` xác nhận API giữ số tiền đầu tiên khi nhận lại cùng ID. README có checklist review theo package. Có thể dùng Global Skill `review` khi cần đánh giá sâu.
- **Debug và phân tích nguyên nhân — Một phần.** `docs/runbook.md` hướng dẫn lấy `batch_id` rồi tái hiện qua CLI và API. `batch_id` chỉ là một phần của đầu vào `id,amount`, và runbook chưa nêu cách lấy fixture đầy đủ hay kết quả mong đợi ở mỗi bước.
- **Bảo mật — Một phần.** `docs/security.md` có quy ước cho fixture, token và log. CI có `govulncheck`, nhưng cài qua `@latest`, nên phiên bản công cụ quét có thể khác giữa các lần chạy.
- **Hiệu năng — Một phần.** `make bench` có benchmark, baseline và ngưỡng điều tra. `BenchmarkRecord` lặp lại cùng ID, nên baseline chủ yếu phản ánh lượt ghi trùng. Tài liệu chưa ghi cấu hình máy và toolchain dùng để đo.
- **Release — Đủ ở mức hướng dẫn.** `docs/release.md` có checklist changelog, verify, tag và smoke test CLI. **UI/trình duyệt — Không áp dụng.** Project chỉ có CLI và HTTP API.

### Khảo sát Skill theo công nghệ

Ngày 06/12/2026, tôi tra Skills.sh với truy vấn `Go 1.22 stdlib go testing httptest golang skill`. `sota-golang` lấy Go 1.25+ làm chuẩn nên lệch phiên bản project. `z-go-stdlib` phù hợp về định hướng nhưng chưa bổ sung quy trình riêng cho batch. `go-test-review` hữu ích khi cần audit test chuyên sâu, còn nhu cầu hiện tại đã có test đích và checklist. Tôi sàng lọc theo nội dung công khai và chưa xác minh revision hay license upstream vì không có ứng viên được đề xuất cài. Phạm vi khảo sát là Go và `net/http`/`httptest`, với GitHub Actions được đánh giá qua workflow hiện có. [sota-golang](https://www.skills.sh/martinholovsky/sota-skills/sota-golang) · [z-go-stdlib](https://www.skills.sh/victorzhuk/skills/z-go-stdlib) · [go-test-review](https://www.skills.sh/johnqtcg/awesome-skills/go-test-review)

### Phê duyệt

Đề xuất **cập nhật `docs/runbook.md`** với một fixture giả lập `id,amount`, kết quả mong đợi ở CLI và HTTP, và lệnh `TestReplay` để xác nhận số tiền được giữ sau khi gửi lại. Có thể xác minh hướng dẫn bằng cách chạy lại các bước với fixture đó. Theo quy trình của `manage-project-skills`, lượt này chỉ đánh giá và đề xuất. Tôi chưa sửa tệp nào.

Bạn có phê duyệt cập nhật `docs/runbook.md` theo phạm vi trên không?
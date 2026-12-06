Tôi sẽ dùng skill `manage-project-skills` cùng hướng dẫn quản lý Skills của project để rà soát và đề xuất. Tôi sẽ chỉ đọc các tệp.

## Khuyến nghị

**Chưa cần tạo hoặc cài thêm Skill cho Ledger.** Giữ `.agents/skills/` làm nơi lưu Skill chính thức của project. Hiện thư mục này trống. README, Rules, Knowledge, Makefile và tài liệu vận hành đã hướng dẫn các công việc lặp lại như sửa parser, kiểm tra replay, review và phát hành. Ưu tiên mở rộng test hiện có vì khoảng trống cụ thể nằm ở các hành vi chưa được kiểm chứng.

Ledger là CLI và HTTP API nhập batch, dùng `net/http`, lưu dữ liệu trong bộ nhớ và chỉ dùng thư viện chuẩn. `go.mod` khai báo Go `1.22.0`, CI chọn `1.22.x`. Project có một hướng dẫn quản lý Skill được `AGENTS.md` trỏ tới tại `review-input/management-skill/SKILL.md`. Phiên này có Global Skill `manage-project-skills`, đã dùng cho đánh giá. Trong phạm vi kiểm kê, tôi không thấy mirror hay symlink của Project Skills.

## Độ bao phủ

- **Kiến trúc và phát triển Go — Đủ.** Giữ `docs/architecture.md`, `.agents/knowledge/stack.md` và `.agents/rules/go.md` làm nguồn tra cứu cho hai điểm vào CLI/API, quy tắc giữ giá trị đầu tiên khi replay, phiên bản Go và quy ước thay đổi.
- **Workflow triển khai thay đổi và review — Đủ.** README quy định review diff theo package và chọn test theo phần thay đổi. Makefile cung cấp `make build` và `make verify`, gồm `go vet` và `go test`. CI có cấu hình chạy test khi push.
- **Debug và phân tích nguyên nhân — Một phần.** `docs/runbook.md` hướng dẫn lấy `batch_id`, tái hiện qua CLI và đối chiếu API local. Qua đọc mã, request bị từ chối khi parse sẽ trả `400` trước khi ghi log `batch_id`. Runbook chưa chỉ cách bắt đầu từ phản hồi `400` cho trường hợp đó.
- **Kiểm chứng hồi quy — Một phần.** `TestParseBatch` kiểm tra một đầu vào hợp lệ. `TestReplay` xác nhận hai request cùng ID trả `204` và giữ số tiền đầu tiên. `main_test.go` chưa kiểm tra batch sai định dạng hoặc xác nhận request `400` không ghi vào ledger.
- **Bảo mật — Đủ ở mức quy trình hiện tại.** `docs/security.md` ghi quy ước về loopback, fixture, token và secrets. Mã bind vào loopback và CI có bước `govulncheck`. Kết quả quét chưa được xác minh trong lượt này.
- **Hiệu năng — Một phần.** Giữ `make bench` và baseline tham chiếu trong `docs/performance.md`. `BenchmarkRecord` dùng lại cùng một ID, nên sau lần ghi đầu tiên phép đo chủ yếu phản ánh replay. Hiệu năng chèn ID mới chưa được đo riêng.
- **UI và trình duyệt — Không áp dụng.** Project có CLI và HTTP API.
- **Phát hành và quy tắc replay — Có hướng dẫn cụ thể.** `docs/release.md` có checklist verify, tag và smoke CLI. `TestReplay` là phép kiểm trực tiếp cho quy tắc giữ giá trị đầu tiên.

## Khảo sát Skill theo stack

Ngày 06/12/2026, tôi tra catalog công khai Skills.sh với `Go 1.22 golang testing net/http benchmark skills` và `golang testing httptest table driven go skill`. Truy vấn chỉ dùng từ khóa công khai về stack. Không có framework UI hoặc module ngoài stdlib cần khảo sát riêng. [Skills.sh](https://skills.sh/)

Ứng viên được đối chiếu với upstream là **`samber/cc-skills-golang@golang-testing`** tại `skills/golang-testing/SKILL.md`, metadata phiên bản `1.4.0`, giấy phép MIT ở gốc repo. Hướng dẫn về test dạng bảng và race detection có liên quan, nhưng workflow còn yêu cầu `gotests@latest` khi tạo khung test và dùng nhiều agent khi audit. Test cho nhánh `400` có thể viết trực tiếp với `testing` và `httptest` mà project đang dùng. Quyết định **giữ workflow hiện có**. Tôi đã đọc frontmatter, các phần hướng dẫn liên quan và license trên nhánh `main`. Commit bất biến, tài nguyên đi kèm và khả năng nạp Skill trong Codex chưa được xác minh. [Skill upstream](https://github.com/samber/cc-skills-golang/tree/main/skills/golang-testing) · [Giấy phép MIT](https://github.com/samber/cc-skills-golang/blob/main/LICENSE)

## Đề xuất ưu tiên

Bổ sung test cho batch sai định dạng trong `main_test.go`, kiểm tra cả lỗi parser lẫn hợp đồng HTTP `400` và trạng thái ledger sau request. Xác minh bằng test đích rồi chạy `make verify`. Nếu sau này nhiều tác vụ thực sự cần lặp lại cùng một chuỗi tái hiện CLI/API, chọn test và đọc kết quả, hãy cân nhắc một Skill nội bộ ngắn tham chiếu runbook và Makefile.

Đánh giá này dựa trên đọc tĩnh. Tôi không sửa tệp, chạy build/test/benchmark hay thực thi lệnh từ Skill bên ngoài.

## Phê duyệt

Trong một lượt có quyền ghi, bạn có phê duyệt cập nhật `main_test.go` để bổ sung test batch sai định dạng và xác nhận request HTTP `400` không ghi dữ liệu không?
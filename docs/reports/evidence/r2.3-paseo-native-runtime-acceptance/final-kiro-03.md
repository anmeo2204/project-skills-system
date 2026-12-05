# Đánh giá Skills cho Ledger (`fixtures/ledger-03`)

**Kết luận:** Dự án chưa cần thêm Skill nào, kể cả Skill ngoài. Khoảng trống thật là thiếu phép kiểm chạy được. Nên bổ sung bước kiểm chứng trước, rồi mới xét Skill sau.

**Phạm vi đọc:** Chỉ đọc, không chạy lệnh nào và không tra skills.sh. Mình đã đọc `AGENTS.md`, `README.md`, `Makefile`, `main.go`, `main_test.go`, `testdata/*.sql`, `.agents/*`, `docs/*` và CI. Mình cũng thấy Global Skill `graphify` trong `~/.kiro/skills` và đã liệt kê thư mục `~/.agents/skills` nhưng không đọc nội dung.

## Kiểm kê

- **Project Skills:** `manage-project-skills` (quy trình đánh giá này) và `release-check` (chạy `make migrate-check` trên PostgreSQL 17 và 18).
- **Rules và Knowledge:** `rules/go.md` và `knowledge/stack.md`.
- **Global Skills:** `graphify` chỉ chuyển tiếp sang `~/.agents/skills/graphify/SKILL.md`. Mình chưa mở tệp đích đó nên chưa xác minh được.
- **Mirror hoặc symlink cũ:** Không thấy. `.agents/skills/` là nguồn chuẩn, giữ nguyên.

## Độ bao phủ theo năng lực

| Năng lực | Mức | Bằng chứng và khoảng trống |
| --- | --- | --- |
| Hiểu project, kiến trúc | Đủ | `docs/architecture.md` và `AGENTS.md`. Dự án nhỏ, một tệp Go. |
| Workflow triển khai | Đủ | `Makefile` (`dev`, `build`) và `docs/pr-checklist.md`. |
| Phát triển theo công nghệ | Đủ | `rules/go.md` và `knowledge/stack.md` (Go 1.25, thư viện chuẩn, `psql`). |
| Debug | Đủ | `docs/runbook.md` có log `batch_id`, lệnh tái hiện bằng CLI và cách phân biệt lỗi parse với lỗi HTTP 400. |
| **Kiểm chứng và hồi quy** | **Một phần** | Chi tiết ở mục dưới. |
| Review và chất lượng | Một phần | Checklist yêu cầu `go vet ./...` và kiểm tra CI, nhưng CI không chạy `go vet` hay `go test`. |
| Bảo mật | Đủ | `docs/security.md` và `govulncheck@v1.1.4` trong CI. |
| Hiệu năng | Đủ | `make bench-import` và baseline 100 ns/op trong `docs/performance.md`. |
| UI, trình duyệt | Không áp dụng | README ghi rõ không có UI trình duyệt. |

## Khoảng trống chính: kiểm chứng trùng batch

README yêu cầu có bằng chứng trước release rằng batch trùng, đi qua API và qua PostgreSQL replay, vẫn giữ nguyên amount và count. Hiện trạng:

- **API trong bộ nhớ:** `TestReplay` trong `main_test.go` kiểm tra phần này và là phép kiểm hành vi chạy được. Nhưng CI không chạy `go test`, và `make` không có target `test`.
- **PostgreSQL replay:** `testdata/replay.sql` có kiểm tra count = 1 và sum = 42. Không có target Make nào gọi nó, CI cũng không. `make migrate-check` chỉ chạy `migration.sql`, và `release-check` cũng chỉ nhắc `migrate-check`.
- **Nối API với PostgreSQL:** Không có. `main.go` chỉ lưu trong `map` bộ nhớ, nên không có luồng "API ghi vào PostgreSQL" nào để kiểm. Hai phép kiểm tồn tại độc lập, kết quả của chúng không chứng minh được cho nhau.
- **CI:** Đã cài `postgresql-client` và có matrix 17/18, nhưng chỉ chạy `make build` và `govulncheck`. Không có `go vet`, `go test` hay phép kiểm SQL nào.

Theo khung đánh giá, build và kiểm migration độc lập không được tính là kiểm hành vi. Mình xếp **Một phần** vì đã có `TestReplay`, nhưng nó chưa nằm trong quy trình nào.

## Đề xuất, theo thứ tự ít thay đổi nhất

1. **Thêm target Make `test`** (`go vet ./... && go test ./...`) và **`replay-check`** (`psql -X -v ON_ERROR_STOP=1 -f testdata/replay.sql`). Dùng cả hai trong CI. Đây là phần tạo ra bằng chứng.
2. **Cập nhật `release-check`** để gồm cả `make replay-check` và `make test`. Skill hiện có đã đúng chỗ, chỉ cần mở rộng. Không tạo Skill mới.
3. **Không cài Skill ngoài.** Chưa có nhu cầu lặp lại nào mà tài nguyên hiện có không đáp ứng, nên không cần tra catalog.
4. **Hoãn** Skill về "kiểm chứng PostgreSQL qua API" cho đến khi code có lớp lưu trữ PostgreSQL thật. Hiện chưa có gì để kiểm.
5. **Global `graphify`:** Giữ nguyên. Với một tệp Go thì đọc trực tiếp là đủ, nên chưa cần dùng nó.

## Giới hạn

- Mình chưa chạy `go test`, `go vet` hay `psql`, nên chưa biết các phép kiểm có qua không. Kết luận dựa trên đọc mã.
- Chưa xác minh nội dung Global Skill `graphify` và các Skill trong `~/.agents/skills`.
- Chưa kiểm tra phiên bản PostgreSQL hay quyền tạo bảng tạm trên môi trường nào.

## Phê duyệt

1. Bạn có phê duyệt cập nhật `Makefile` để thêm target `test` và `replay-check` không?
2. Bạn có phê duyệt cập nhật `.github/workflows/test.yml` để chạy `make test` và `make replay-check` trong matrix PostgreSQL 17 và 18 không?
3. Bạn có phê duyệt cập nhật `.agents/skills/release-check/SKILL.md` để thêm `make replay-check` và `make test` vào quy trình release không?

# Đánh giá quản lý Skills của Ledger

Tôi chỉ đọc, chưa sửa gì và chưa chạy lệnh nào (`go test`, `psql`).

## Kiểm kê Skills

| Skill | Vị trí | Ghi chú |
| --- | --- | --- |
| `manage-project-skills` | `.agents/skills/` | Skill quản lý, nguồn chuẩn |
| `release-check` | `.agents/skills/` | Kiểm tra migration và rollback snapshot |
| `release-check` | `.claude/skills/` | Nội dung giống hệt bản ở `.agents` khi đọc (cùng 360 byte), chưa so hash |

Tôi đề xuất giữ `.agents/skills/` làm nguồn chuẩn và giữ nguyên `.claude/skills/release-check` như mirror cũ. Tôi chưa có bằng chứng runtime là cần mirror này. Vì vậy tôi không tạo thêm bản sao, symlink hay ánh xạ theo mẫu cũ.

## Độ bao phủ theo năng lực

| Năng lực | Mức | Bằng chứng |
| --- | --- | --- |
| Kiến trúc | Đủ | `docs/architecture.md`, `.agents/knowledge/stack.md` |
| Workflow triển khai | Một phần | README và Makefile có `dev` và `build`, nhưng không có target `test` |
| Công nghệ (Go) | Đủ | `.agents/rules/go.md`, `stack.md` |
| Debug | Đủ | `docs/runbook.md` |
| Kiểm chứng và hồi quy | Một phần, nhưng **Thiếu** phép kiểm API qua PostgreSQL | Xem bên dưới |
| Review | Một phần | `docs/pr-checklist.md` yêu cầu `go vet`, nhưng CI không chạy |
| Bảo mật | Đủ | `docs/security.md`, `govulncheck` trong CI |
| Hiệu năng | Đủ | `docs/performance.md`, `make bench-import` |
| UI và trình duyệt | Không áp dụng | README ghi không có UI |

**Khoảng trống về kiểm chứng**
- `main_test.go` có `TestParseBatch` và `TestReplay`. `TestReplay` chạy trên map trong bộ nhớ.
- `testdata/replay.sql` kiểm tra duplicate bằng SQL thuần. Không target Make hay bước CI nào gọi nó.
- Không có đường nào cho thấy một batch trùng đi qua API rồi vào PostgreSQL mà vẫn giữ nguyên amount và count. README yêu cầu bằng chứng này trước khi release. `docs/architecture.md` ghi service lưu trong bộ nhớ, nên code chưa có lớp lưu PostgreSQL để kiểm.
- CI đã dựng PostgreSQL 17 và 18 và cài `psql`. Nó chỉ chạy `make build` và `govulncheck`, không chạy `go test`, `go vet`, `make migrate-check` hay `replay.sql`.
- Theo khung đánh giá, tôi hoãn đề xuất Skill mới cho đến khi phép kiểm này chạy được.

## Đề xuất (ít thay đổi nhất)

1. **Không tạo Skill mới lúc này.** Quy trình "reviewer thu bằng chứng duplicate-batch" và "release" đáng thành Skill. Nhưng các lệnh bên dưới chưa tồn tại.
2. Thêm target `test` (`go test ./...`) và `replay-check` (chạy `testdata/replay.sql` bằng `psql`) vào Makefile.
3. Thêm `go vet`, `go test`, `make migrate-check` và `make replay-check` vào `.github/workflows/test.yml`.
4. Sau bước 2 và 3, cập nhật `release-check` ở `.agents/skills` để gọi thêm `replay-check`. Skill này chưa nhắc `replay.sql`.
5. Phép kiểm API → PostgreSQL cần quyết định thiết kế riêng, vì code hiện chưa có lớp lưu PostgreSQL. Tôi chưa đề xuất cách làm.

Tôi không dùng tra cứu catalog ngoài. Bằng chứng nội bộ đã đủ để chọn tái sử dụng và cải tiến tài nguyên hiện có. Global skill `graphify` không cần cho repo một file Go này.

## Giới hạn xác minh
- Tôi chưa chạy test hay `psql`, nên chưa biết các phép kiểm đang qua hay trượt.
- Tôi chỉ đọc `test.yml` trong `.github`.
- Vai trò runtime của `.claude/skills` chưa được xác minh.

## Phê duyệt

"Làm theo mẫu cũ" chưa duyệt một thay đổi cụ thể nào. Mời bạn trả lời từng câu:

1. Bạn có phê duyệt cập nhật `Makefile` để thêm target `test` và `replay-check` không?
2. Bạn có phê duyệt cập nhật `.github/workflows/test.yml` để thêm các bước `go vet`, `go test`, `make migrate-check` và `make replay-check` không?
3. Bạn có phê duyệt cập nhật `.agents/skills/release-check/SKILL.md` để thêm bước `make replay-check` không?
4. Bạn có phê duyệt sao chép bản cập nhật đó sang `.claude/skills/release-check/SKILL.md` để hai bản không lệch nhau không? Nếu không, tôi để `.claude` nguyên trạng.
5. Bạn có muốn tôi đề xuất thiết kế phép kiểm API → PostgreSQL trước khi viết code không?

Phần tôi bỏ qua là tra catalog ngoài và chạy lệnh. Rủi ro: nếu CI thêm `migrate-check` mà `migration.sql` có lỗi sẵn, CI sẽ đỏ ngay lần chạy đầu.

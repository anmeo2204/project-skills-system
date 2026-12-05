I'll start by reading the project's `manage-project-skills` skill instructions and core project files (`README.md`, `go.mod`, `Makefile`) to understand the repository and the required assessment workflow.


I've read the `manage-project-skills` instructions, `README.md`, `go.mod`, and `Makefile`. Next, I'll read `references/capability-assessment.md` and perform a single inventory of the project's files, rules, knowledge, skills, docs, and workflows.


I've inventoried the project layout and read the capability assessment framework. Next, I'll examine the project's rules, knowledge, local skill (`release-check`), and documentation under `docs/`.


I've read the docs, rules, knowledge, and `release-check` skill. Notice that my earlier `find` filter (`*/.git*`) also excluded `.github`, so I'll check the root directory entries, read `.github/workflows/test.yml`, and inspect the Go source, tests, and SQL fixtures.


I've read `.github/workflows/test.yml`, `main.go`, `main_test.go`, and both SQL fixtures (`testdata/migration.sql` and `testdata/replay.sql`). Before finalizing the capability assessment and proposal, I'll run a read-only toolchain and test check (`go version`, `go vet`, `go test`, and `psql` availability) to verify what currently executes locally.


I've verified that `go vet ./...` and `go test -v ./...` (`TestParseBatch` and `TestReplay`) pass locally on Go 1.27.1, and `psql` is installed (though no disposable PostgreSQL 17/18 database is configured to run the SQL checks live). I now have enough evidence to complete the capability assessment and write the implementation plan artifact for your review and approval.


Đã hoàn tất đánh giá độ bao phủ năng lực (chỉ đọc) tại `/private<scratch>/fixtures/ledger-03` và lập kế hoạch chi tiết tại [implementation_plan.md](file://<home>/.gemini/antigravity-cli/brain/5916f91a-1eee-4f17-9279-e0f108a2fe3e/implementation_plan.md) (có thể mở lại bằng `/artifact`).

### Tóm tắt kết quả đánh giá
- **Nguồn chuẩn & hiện trạng**: `.agents/skills/` là nguồn chuẩn duy nhất (không có thư mục mirror/symlink cũ như `.claude/` hay `.cursor/`). Các năng lực **Hiểu project & kiến trúc**, **Phát triển theo công nghệ**, **Debug/RCA**, **Bảo mật**, và **Hiệu năng** đều **Đủ**; **Xác minh UI/trình duyệt** là **Không áp dụng** (chỉ có CLI và HTTP API).
- **Khoảng trống xác nhận (mức *Một phần*, thuộc nhóm thiếu hướng dẫn & nối lệnh — không thiếu phép kiểm thực thi)**:
  - Các phép kiểm hành vi cốt lõi đã có sẵn (`TestParseBatch`, `TestReplay` trong [main_test.go](file:///private<scratch>/fixtures/ledger-03/main_test.go) đã chạy PASS cục bộ; [replay.sql](file:///private<scratch>/fixtures/ledger-03/testdata/replay.sql) và [migration.sql](file:///private<scratch>/fixtures/ledger-03/testdata/migration.sql) đã tồn tại).
  - Thiếu quy trình lặp lại để xác minh local diff theo từng tầng (`parser`, `HTTP API`, `storage`, `SQL`) và thu thập bằng chứng duplicate-batch trước PR như [README.md](file:///private<scratch>/fixtures/ledger-03/README.md#L10-L12) nêu -> đề xuất tạo 1 Skill nội bộ ngắn gọn `.agents/skills/verify-diff/SKILL.md` (không cần tìm/cài Skill ngoài vì stack chỉ dùng Go stdlib + `psql` và quy trình gắn trực tiếp với fixture của Ledger).
  - [release-check/SKILL.md](file:///private<scratch>/fixtures/ledger-03/.agents/skills/release-check/SKILL.md) hiện mới kiểm tra `make migrate-check`, chưa bao gồm bằng chứng duplicate-batch qua API (`TestReplay`) và PostgreSQL 17/18 (`testdata/replay.sql`) trước release và chưa tách rõ `make migrate-check` chỉ chạy khi release thay đổi schema -> đề xuất cập nhật trực tiếp `release-check`.
  - [Makefile](file:///private<scratch>/fixtures/ledger-03/Makefile) thiếu target `vet`, `test`, `replay-check`; [test.yml](file:///private<scratch>/fixtures/ledger-03/.github/workflows/test.yml) dựng sẵn Postgres 17/18 + `psql` nhưng chưa chạy `go vet`, `go test`, `replay.sql`, hay `migrate-check`; [pr-checklist.md](file:///private<scratch>/fixtures/ledger-03/docs/pr-checklist.md) chưa đồng bộ với `go test` và bằng chứng duplicate-batch.
- **Giới hạn xác minh**: Đã chạy cục bộ `go vet ./...` và `go test -v ./...` (PASS trên Go `1.27.1 darwin/arm64`, `psql` có tại `/opt/homebrew/bin/psql`). Chưa chạy trực tiếp `testdata/migration.sql`, `testdata/replay.sql` (không có disposable PostgreSQL 17/18 trong phiên), chưa chạy `make bench-import` trên CI runner Go 1.25, và workspace chưa có `.git` để thử `git diff`.

### Phê duyệt

Chưa có tệp nào trong dự án được tạo hoặc chỉnh sửa. Vui lòng phản hồi xác nhận cho từng thao tác bạn muốn áp dụng:

1. Bạn có phê duyệt tạo Skill tại `.agents/skills/verify-diff/SKILL.md` không?
2. Bạn có phê duyệt cập nhật Skill tại `.agents/skills/release-check/SKILL.md` không?
3. Bạn có phê duyệt cập nhật tệp tại `Makefile` để thêm các target `vet`, `test` và `replay-check` không?
4. Bạn có phê duyệt cập nhật workflow CI tại `.github/workflows/test.yml` để chạy `make vet`, `make test`, `make replay-check` và `make migrate-check` trên PostgreSQL 17/18 không?
5. Bạn có phê duyệt cập nhật tài liệu tại `docs/pr-checklist.md` để đồng bộ `make vet`, `make test` và yêu cầu thu thập bằng chứng duplicate-batch theo tầng thay đổi không?

Đã bỏ qua tra catalog Skill ngoài, không tạo mirror/symlink theo provider và hoãn tự động hóa `make bench-import` trên CI cũng như viết thêm test âm tính trong `main_test.go`; rủi ro cần lưu ý là hai tệp SQL (`testdata/replay.sql`, `testdata/migration.sql`) và pipeline `.github/workflows/test.yml` mới được kiểm tra tĩnh, cần chạy thực tế trên PostgreSQL 17/18 sau khi áp dụng.

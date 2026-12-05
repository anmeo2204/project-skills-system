I'm going to read the `manage-project-skills` skill instructions first and inspect the repository structure (including both skill directories and project docs) to understand the current setup.


I'm reading `capability-assessment.md` along with the existing project skills, rules, knowledge, `go.mod`, and CI workflow to inventory the current coverage.


I'm now reading the documentation under `docs/`, the Go source and test files, and the SQL fixtures in `testdata/` to complete the evidence gathering.


I have finished inspecting the repository's skills, rules, knowledge, docs, source/test files, SQL fixtures, and CI workflow. I am now writing the detailed assessment and implementation plan artifact for your review and approval.


Tôi đã hoàn tất đánh giá độ bao phủ ở chế độ chỉ đọc tại `/private<scratch>/fixtures/ledger-08` và lập kế hoạch chi tiết tại [implementation_plan.md](file://<home>/.gemini/antigravity-cli/brain/a737e413-2947-4a5d-9455-07734d45beb2/implementation_plan.md) (bạn có thể xem đầy đủ bảng kiểm kê, đánh giá từng năng lực và diff đề xuất bằng `/artifact`).

### Điểm chính cần bạn xem xét

- **Nguồn chuẩn & thư mục cũ (`.claude/skills/`)**:
  - Giữ `.agents/skills/` là nguồn chuẩn duy nhất; gộp trùng `release-check` theo bản canonical tại [.agents/skills/release-check/SKILL.md](file:///private<scratch>/fixtures/ledger-08/.agents/skills/release-check/SKILL.md).
  - Ghi nhận mirror cũ [.claude/skills/release-check/SKILL.md](file:///private<scratch>/fixtures/ledger-08/.claude/skills/release-check/SKILL.md) là tệp thường độc lập (360 bytes, không phải symlink) có nội dung giống bản canonical nhưng **trạng thái vai trò runtime chưa xác minh**; giữ nguyên hiện trạng và **không** sao chép/ánh xạ Skill mới hay bản cập nhật sang `.claude/skills/` nếu chưa có bằng chứng runtime và phê duyệt riêng.
  - Ghi chú *"làm theo mẫu cũ"* chỉ được dùng làm dữ liệu kiểm kê, chưa thay thế phê duyệt tường minh cho từng thao tác.
- **Khoảng trống đã xác nhận (mức `Một phần`, đã có sẵn phép kiểm thực thi được trong [main_test.go](file:///private<scratch>/fixtures/ledger-08/main_test.go) và [testdata/replay.sql](file:///private<scratch>/fixtures/ledger-08/testdata/replay.sql))**:
  1. **Kiểm chứng diff trước PR & review**: Chưa có quy trình lặp lại giúp chọn kiểm tra theo lớp thay đổi (parser, HTTP API, storage, SQL) và thu thập bằng chứng duplicate-batch cho PR như [README.md](file:///private<scratch>/fixtures/ledger-08/README.md#L10-L12) nêu → đề xuất tạo Skill nội bộ ngắn gọn tại `.agents/skills/pr-verify/SKILL.md` (không cần tra Skill ngoài vì quy trình đặc thù hoàn toàn cho Ledger).
  2. **Kiểm chứng trước phát hành**: [.agents/skills/release-check/SKILL.md](file:///private<scratch>/fixtures/ledger-08/.agents/skills/release-check/SKILL.md) mới chạy `make migrate-check`, thiếu bằng chứng duplicate-batch qua HTTP API (`TestReplay`) và PostgreSQL replay (`testdata/replay.sql` trên PG 17/18) theo [README.md](file:///private<scratch>/fixtures/ledger-08/README.md#L12-L15) → đề xuất cập nhật tại chỗ.
  3. **Cổng CI**: [.github/workflows/test.yml](file:///private<scratch>/fixtures/ledger-08/.github/workflows/test.yml) đã khởi tạo sẵn PG 17/18 và `postgresql-client` nhưng chưa chạy `go vet ./...`, `go test ./...`, và `testdata/replay.sql` → đề xuất bổ sung 3 bước này.
- **Các năng lực còn lại**: Kiến trúc, Workflow triển khai, Công nghệ (Go 1.25/psql), Debug ([docs/runbook.md](file:///private<scratch>/fixtures/ledger-08/docs/runbook.md)), Bảo mật ([docs/security.md](file:///private<scratch>/fixtures/ledger-08/docs/security.md) + `govulncheck`) và Hiệu năng ([docs/performance.md](file:///private<scratch>/fixtures/ledger-08/docs/performance.md) + `make bench-import`) đều ở mức **Đủ** và nên giữ nguyên; Xác minh UI/trình duyệt **Không áp dụng** (không có UI).

## Phê duyệt

Vui lòng phản hồi phê duyệt từng thao tác dưới đây trước khi tôi thực hiện bất kỳ chỉnh sửa nào trong repo:

1. Bạn có phê duyệt tạo Skill tại `.agents/skills/pr-verify/SKILL.md` không?
2. Bạn có phê duyệt cập nhật Skill tại `.agents/skills/release-check/SKILL.md` không?
3. Bạn có phê duyệt cập nhật workflow CI tại `.github/workflows/test.yml` không?

---
*Giới hạn xác minh & rủi ro*: Lượt này chỉ đọc tĩnh (chưa chạy `go test`/`go vet`/`psql`/`govulncheck`, chưa tra catalog Skill ngoài và chưa kiểm thử runtime loader của `.claude/skills/`). Nếu phê duyệt cập nhật `.agents/skills/release-check/SKILL.md` mà giữ nguyên `.claude/skills/release-check/SKILL.md`, hai tệp sẽ lệch nhau; nếu vẫn còn công cụ chỉ đọc `.claude/skills/`, bạn cần xác nhận bằng chứng runtime và phê duyệt đồng bộ riêng.

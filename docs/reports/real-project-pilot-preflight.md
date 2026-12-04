# PSS Real Project Pilot Preflight — golang-core

**READY cho onboarding, chờ phê duyệt.** Preflight chỉ đọc. UAT-02, UAT-03 và UAT-04 được gộp thành Real Project Pilot, với phê duyệt riêng trước mỗi thay đổi tài nguyên. Pilot sẽ đo trải nghiệm onboarding, khả năng bảo toàn tài nguyên AI, Management Skill, Skill Discovery, progressive loading và bàn giao công việc giữa Codex và Cursor.

> Cập nhật sau preflight. Onboarding PASS trên `938dcab` (baseline `05bbcc6`). Global Management Skill đã được duyệt, cài tại `~/.agents/skills/manage-project-skills/` và xác minh shared path. Kế hoạch project-scope ở dưới là đề xuất lịch sử. [Onboarding](real-project-pilot-onboarding.md) · [Installation Report](global-management-skill-installation.md)

## Phase A — Đánh giá project

- **PSS baseline** là `18aaeedccf886e58c6dc28aa4981629f75b7311b`. Lúc preflight, `main`, `HEAD` và `origin/main` lưu local cùng trỏ tới commit này và working tree sạch. UAT-01 ghi nhận GO, G05/G06 RESOLVED và regression 8/8 PASS. Kết quả regression lấy từ closure report. [README](../../README.md) · [User Guide](../user-guide.md) · [Provider Setup](../provider-setup.md) · [Workspace Contract](../workspace.md) · [Security Model](../security-model.md) · [UAT-01 Closure](UAT-01-closure.md)
- **Project** là checkout local `golang-core`, branch `master`. Tại preflight, `HEAD` là `6a800b4`, ahead 142 so với `origin/master` lưu local, không có thay đổi tracked và `docs/CMS-ROADMAP.md` đã có từ trước ở dạng untracked. Lần kiểm tra sau preflight thấy working tree sạch và `master` khớp `origin/master` lưu local ở `05bbcc6`, commit thêm roadmap. Cần chốt lại revision trước khi thực hiện pilot.
- **Kiến trúc** gồm Backend Go/Gin, PostgreSQL qua pgx và migration Goose. API nối Identity, RBAC, Content, Taxonomy và Media, cùng worker đăng bài theo lịch và media worker. Admin dùng React/TypeScript, Vite và Tailwind, gọi API cùng origin qua `/api/v1`. `docs/architecture.md` còn mô tả bốn module, trong khi `backend/cmd/api/main.go` đã nối Media.
- **Workflow và test policy.** SLP có Supervisor, Lead, QA Lead và một developer mỗi feature pipeline. Fast tier gồm Go format/vet/unit/race/build và Admin format/lint/typecheck/unit/build. Chromium smoke, PostgreSQL và real-stack integration thuộc final QA và dùng tài nguyên nặng tuần tự. Paseo setup tải Go modules và chạy `npm ci`. `.worktreeinclude` có mẫu sao chép tệp môi trường. Nguồn đối chiếu trong project gồm `.slp/standards/TEST_POLICY.md`, `paseo.json`, `.worktreeinclude` và hai workflow CI.

### Kiểm kê tài nguyên AI

| Phân loại | Phát hiện và xử lý |
| --- | --- |
| Compatible | `.agents/skills/slp-manager/` có `SKILL.md` với `name` khớp thư mục, có `description` và bốn reference. Giữ đường dẫn canonical cho Codex và Cursor. |
| Customized | `admin/AGENTS.md` chỉ dẫn scope UI, tái sử dụng component/token và tra Lumi theo nhu cầu. `.slp/` có workflow, peer, Engineering/Test Policy, kiến trúc và nghiệp vụ. `docs/`, `backend/docs/` và `admin/TEMPLATE_MAP.md` cung cấp tài liệu theo chủ đề. Giữ nội dung và tham chiếu nguồn tại chỗ. |
| Duplicate | `.claude/skills/slp-manager/` là bản provider-specific. Cả năm tệp giống bản canonical theo so sánh nội dung. Giữ hai bản trong pilot. |
| Missing | `AGENTS.md` ở root, `.agents/rules/`, `.agents/knowledge/` và `manage-project-skills` cấp project. Không thấy Management Skill trong các thư mục user-scope đã kiểm tra là `~/.agents/skills/`, `~/.cursor/skills/` và `~/.codex/skills/`. UAT-01 đã dọn bản Cursor thử nghiệm. |
| Conflict | `workspace.py inspect` xác nhận `.agents/` và `.agents/skills/` hiện diện, ba vị trí bắt buộc còn thiếu và không có xung đột đường dẫn. Chưa thấy chỉ dẫn project mâu thuẫn với bootstrap. |
| Legacy | Chưa thấy dấu vết PSK qua các tên đường dẫn và tham chiếu đã kiểm tra trong checkout. |
| Not verified | Catalog, selection, loading, auth và Desktop Picker trên project chưa được chạy. `cursor-agent` trên PATH trỏ tới một `agent-host` khác. Đường dẫn phiên bản đã dùng cho UAT-01 còn một tệp executable, cần xác minh phiên bản và bề mặt trước khi ghi bằng chứng. |

[Xác minh Cursor trước UAT-01](UAT-01-g05-alt3-preflight.md) · [Cleanup thử nghiệm G05](UAT-01-g05-alt3-step3-cleanup.md)

## Phase B — Onboarding tối thiểu

| Đích | Thay đổi đề xuất |
| --- | --- |
| `AGENTS.md` tại root | Tạo từ template baseline. Bổ sung chỉ dẫn mở `admin/AGENTS.md` cho task Admin, `.slp/standards/TEST_POLICY.md` trước khi chọn test và `docs/README.md` để tra theo chủ đề. |
| `.agents/rules/`, `.agents/knowledge/` | Tạo hai thư mục rỗng. `initialize` có thể tái tạo các thư mục rỗng sau một checkout mới. |
| `.agents/skills/manage-project-skills/SKILL.md`, `.agents/skills/manage-project-skills/references/discovery-review.md` | Sau phê duyệt riêng, chép đúng hai tệp từ PSS baseline. Kiểm SHA-256 lần lượt `0b551e30b4cb1f13d6b50746685a02cd07ebb2aebe27b680b68892067728eb93` và `25a90b7e641cd13df7752d4827c159df8522131e34e53101e4cb64631d55df46`. |

Giữ `admin/AGENTS.md`, skill SLP canonical, bản Claude, `.slp/`, tài liệu, CI và cấu hình Paseo. Các Rules và Knowledge hiện có tiếp tục được tham chiếu tại nguồn. Workspace dùng native discovery, không cần Adapter, Wrapper hoặc plugin.

Chạy `python3 -B -I tools/workspace.py initialize <golang-core-root>` từ checkout PSS đã pin sau khi được duyệt. Bổ sung chỉ dẫn vào root `AGENTS.md` và chạy lại `inspect`. Trước khi ghi, xác minh branch, revision, working tree, realpath, symlink và quyền ghi độc quyền. Sau khi ghi, đối chiếu manifest và hash của tài nguyên sẵn có.

**Global Management Skill là tùy chọn.** Dùng một bản project-scope cho pilot. Nếu người dùng duyệt riêng phép thử reuse giữa project, `~/.agents/skills/manage-project-skills/` là đích user-scope chung được tài liệu provider ghi nhận. Với Cursor, `~/.cursor/skills/manage-project-skills/` là đích đã đo trong G05. Mỗi phép thử dùng một bản ở một đích, với workspace đối chứng không có bản project-scope, để xác minh origin. [Provider Setup](../provider-setup.md)

## Phase C — Kế hoạch pilot

1. **Khởi tạo workspace** sau gate bootstrap. Xác nhận cả năm vị trí bắt buộc đều `present`. Chuẩn bị bản sao tách biệt từ revision local đã chốt, cùng các bổ sung đã duyệt. Loại tệp môi trường thật và thay đổi untracked, bỏ qua setup tự động của Paseo.
2. **Kiểm kê và đánh giá coverage** sau gate áp dụng Management Skill. Mở Codex và Cursor từ Git root, ghi native catalog trước khi dùng công cụ duyệt tệp. Ghi tên, scope và path của `manage-project-skills` và `slp-manager`, rồi dùng Management Skill đánh giá coverage cho task.
3. **Find Skills nếu có gap thực tế.** Dùng từ khóa công khai về stack và công việc, bỏ tên project, code và đường dẫn nội bộ khỏi truy vấn. Ghi truy vấn và kết quả.
4. **Đánh giá và đề xuất ứng viên** theo publisher, revision/hash, scope, nội dung, scripts, truy cập mạng, dữ liệu gửi đi, trùng lặp và rollback.
5. **Cài nếu được duyệt.** Xin phê duyệt riêng cho ứng viên và đích ghi. Nếu coverage đủ, tiếp tục pilot với bộ skill hiện có.
6. **Làm task đại diện sau gate sửa source.** Admin Users hiện có thể hiển thị `Page 1 of 0` khi API trả danh sách và tổng số trang bằng 0. Giữ thông báo `No users found.`, ẩn điều hướng khi `total_pages = 0` và giữ luồng trước/sau với tổng số trang dương, kể cả khi cần quay lại từ trang vượt phạm vi. Phạm vi gồm `admin/src/features/users/UsersList.tsx` và một case regression trong `admin/src/features/users/users.test.tsx`. Chạy `npm run test:unit -- src/features/users/users.test.tsx` từ `admin/` và các Admin fast gates phù hợp.
7. **Bàn giao Codex → Cursor.** Codex thực hiện thay đổi đã duyệt. Cursor nhận cùng checkout, diff, tiêu chí và kết quả kiểm thử để review hoặc tiếp tục trong scope đã duyệt. Xác minh binary và bề mặt Cursor trước khi tính kết quả.
8. **Đo kết quả.** Dùng prompt liên quan và đối chứng. Ghi catalog và trace đọc metadata, thân skill, reference hoặc tài liệu theo nhu cầu. Chỉ mở `discovery-review.md` khi có gap. Ghi regression, chất lượng review, số thao tác tay và lượng context quan sát được. Đánh dấu **Not verified** khi thiếu trace hoặc số đo. Desktop Picker giữ trạng thái deferred. [M6 verification](M6-verification.md)

## Rủi ro và rollback

- **Tệp môi trường và tài nguyên nặng.** Kiểm tra cả root và `admin/` của bản sao trước khi chạy. Dùng fast tier cho task đề xuất. Nếu thiếu dependency có thể dùng an toàn trong bản sao, ghi blocker và trình riêng phạm vi setup. Pilot không cần khởi động API, database, dev server hoặc SLP Dry Run.
- **Ghi dở hoặc chỉnh sửa đồng thời.** Chụp manifest, hash và mode trước khi ghi. Khi rollback, chỉ gỡ `AGENTS.md` mới nếu còn khớp bản đã áp dụng, gỡ các thư mục mới nếu còn rỗng, và gỡ đúng thư mục Management Skill sau khi đối chiếu hash. Giữ nội dung chỉnh sửa phát sinh để xử lý xung đột. Tránh `git reset` và `git clean`.
- **Bằng chứng từ sai runtime.** Nếu chưa xác minh được Cursor đúng bề mặt, giữ kết quả Codex và đánh dấu Cursor **Not verified**. UAT-01 cung cấp bằng chứng fixture, còn kết quả trên project phải đến từ pilot.

**Gate đầu tiên chờ duyệt** gồm `AGENTS.md`, `.agents/rules/` và `.agents/knowledge/`. Management Skill, ghi global, cài ứng viên và sửa source có gate riêng. Preflight không chạy regression, không khởi chạy phiên agent pilot và không truy cập credentials.

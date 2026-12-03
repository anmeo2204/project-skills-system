# M3 — Verification evidence

## Nguồn và môi trường

Ngày 2026-12-04 (Asia/Ho_Chi_Minh), macOS 27.2.1 (26B131), arm64, APFS, Node 22.23.4 và npm 10.9.9. Gói npm `skills@1.10.0` báo revision `45961128e9e3ef2e3e7d4214bef9d4a1a3949bd6`. SHA-512 khớp integrity của npm `GCi3k1IoaJuRlra9ebby+ANYphAnkBiehRm6ql+FIGA33pM6cLGTWLyrzC+Pxt5HIT95q5o92niW8B0oKWM2fQ==`. Tarball mã nguồn tại commit này khớp SHA-256 `8f645cb8e6fc3da25d26c72e07d87d1b11651294b41de22f9bee657ae19ad787` đã ghi ở M0.1. Đọc entry point, parser, installer, lock, update, remove, init và test lỗi lock. Chuẩn bị gói trong fixture qua npm với `--ignore-scripts --no-audit --no-fund`. Dependencies chạy gồm nostics 1.4.0, tar 7.5.24 và yaml 2.9.1. [Release](https://github.com/vercel-labs/skills/releases/tag/v1.10.0) · [Metadata npm](https://registry.npmjs.org/skills/1.10.0) · [M0.1](M0.1-skills-cli.md)

Chạy `node <fixture>/tool/node_modules/skills/bin/cli.mjs` với `env -i`, HOME/XDG/TMPDIR riêng và telemetry tắt. `sandbox-exec` chặn ghi ngoài fixture, đọc checkout và home thật, chặn mạng với ca local. Ca well-known chỉ mở kết nối loopback đến cổng HTTP của fixture. Probe đọc state thật, ghi ngoài fixture và mở TCP khi chặn mạng đều nhận `EPERM`. Tệp tạm dưới TMPDIR có cache biên dịch Node. Thao tác Skills CLI chỉ dùng tài nguyên Markdown tự tạo, ngoài các ca đo không chạy agent.

## Ca kiểm tra

Manifest dùng đường dẫn tương đối, loại tệp, mode, SHA-256 nội dung hoặc đích symlink. Mỗi ca chạy dưới project con riêng trong fixture. Kiểm tra `skills --version` trả `1.10.0`. Các tên agent trong bảng là argument và đích ghi của Skills CLI trên môi trường trên.

| Task | Thao tác và kết quả quan sát |
| --- | --- |
| Skills CLI verification | `add ../src --skill alpha --agent codex kiro-cli --yes` tạo `.agents/skills/alpha` và symlink tương đối `.kiro/skills/alpha → ../../.agents/skills/alpha`. Ca riêng với `--agent kiro-cli --copy` tạo thư mục thật `.kiro/skills/alpha`, nguồn và đích trùng byte, lock lưu `installMode: copy`. `check --project` trên nguồn local báo không có skill để cập nhật. |
| Safe Install | Nguồn gồm một `SKILL.md` với frontmatter tối thiểu và chỉ dẫn đọc fixture. `add <source> --list` trả 0, manifest project giữ nguyên. Cài có tên và đích tường minh trên project sạch, giữ nguyên `AGENTS.md`. Ca trùng tên có canonical và symlink đang dùng. Đối chiếu đích phát hiện xung đột; nhánh kiểm kê giữ nguyên cả manifest. |
| Inventory và Source Tracking | `list --json` báo `tracked`; đối chiếu trực tiếp đích canonical và Kiro CLI khi danh sách agents chỉ nêu Kiro CLI. Lock project schema 2 ghi `source: ../src`, `sourceType: local` và `computedHash: 5ec7d71a8c90049dee427d759c9e9ed0f9e38004bbf8168761974c9a829edc3d` cho alpha. Beta lưu URL fixture, `sourceType: well-known`, `wellKnownDigest` và `computedHash`. |
| Update Check | HTTP fixture trả index discovery 0.2.0 tại `/.well-known/agent-skills/index.json`, một artifact `skill-md` tại `/artifact` cùng digest. Cài beta từ r1. `check --project` trả 0 ở r1 và 1 với thông báo có bản mới khi server chuyển r2. Manifest và lock giữ nguyên ở cả hai lượt. |
| Safe Update | Duyệt mô phỏng trên hash r2, đọc lại r3 và dừng vì hash khác. Manifest giữ nguyên. Ca đo riêng với `update beta --project --yes` và home cô lập chưa có profile agent phát sinh 155 đường dẫn mới, gồm `.adal/skills/beta` và `.aider-desk/skills/beta`. Hoàn tác fixture và so manifest. Phục vụ lại đúng snapshot r2 đã review rồi chạy `add <URL-fixture> -s beta -a codex kiro-cli -y`. Diff chỉ đổi `.agents/skills/beta/SKILL.md` và `skills-lock.json`. Symlink giữ nguyên. |
| Remove | Gắn thêm ánh xạ `.claude/skills/beta` trong fixture. Với marker `<HOME-cô-lập>/.kiro`, `remove beta --agent claude-code -y` chỉ bỏ symlink Claude và giữ nguyên consumer Kiro, canonical, lock. `remove beta -y` sau đó bỏ canonical, ánh xạ còn lại và mục beta. `AGENTS.md` giữ nguyên. Quy trình PSS kiểm kê consumer trước khi dùng lệnh gỡ. |
| Custom Skill Creation | Chạy `init custom-fixture` từ `.agents/skills/`; kiểm tra tên frontmatter, sửa description rồi chạy lại. CLI báo đã có, manifest cả project giữ nguyên sau lần lặp. |
| Restore và Rollback | Sửa locally beta, `check --project` trả 1 và báo local changes. Dừng ca restore, byte local giữ nguyên. Tác giả fixture khôi phục nội dung mẫu cho thử nghiệm tiếp theo. Xóa bản canonical của fixture, `install --dry-run --agent codex kiro-cli` giữ nguyên manifest. `install --frozen-lockfile --agent codex kiro-cli` phục hồi đúng SHA-256 và mode của snapshot r2, symlink trỏ lại bản canonical và lock giữ nguyên. Ca lỗi ghi lock bên dưới kiểm chứng phục hồi nội dung có trước. |

Để tái lập fixture beta, chọn `name: beta`, `description: Harmless PSS fixture`, hai dòng phân cách YAML `---` và thân `Read fixture r1.` sau một dòng trống, kết thúc bằng LF. Dùng cùng nội dung với `r2`, `r3`. Index khai báo `$schema: https://schemas.agentskills.io/discovery/0.2.0/schema.json` và một phần tử `skills` có `name`, `description`, `type: skill-md`, `url: /artifact` và `digest: sha256:<hash của SKILL.md>`. Phục vụ trên `127.0.0.1` với cổng riêng.

| Nội dung beta | SHA-256 |
| --- | --- |
| r1 | `f3121536e3dbce88d34a1f8ba9c34c7fe02de93045c3fb4d2f571e9abff6993b` |
| r2 | `c40e4586a666970477de58280b0a2f04e04bd9338fb2dc41921a84475d9d6980` |
| r3 | `f8c5fd10ae102edd2807caa14b893d08d6590d9429b41d1a0b3bc5722ed7b62f` |

## Lỗi ghi lock và phục hồi

Fixture có `.agents/skills/alpha/SKILL.md` tự soạn, tệp `fixture-note` mode `0750`, symlink Kiro, lock project schema 2 rỗng mode `0444`, `AGENTS.md` và skill không liên quan. Sao snapshot với byte/mode và giữ symlink. Cho CLI chạy đè có chủ đích trong fixture theo ca upstream. `add ../src -s alpha -a codex kiro-cli -y` trả 1 với `EACCES` và thông báo đã cài nhưng không ghi được lock. Lock và symlink giữ nguyên. Canonical đổi SHA-256 từ `a7f5e887ca1ea71ddf20c43af818eff5c52fefdb021b9cf36db097e55a9bef2b` sang `fc951f66a65503fc1ffe75553e58b55f7726ba29856c25fdd39216f07cf8785b`, note bị xóa. Phục hồi chỉ canonical từ snapshot. Manifest toàn project sau phục hồi bằng manifest trước thao tác, gồm mode `0750`, lock `0444`, symlink, skill không liên quan và `AGENTS.md`. [Ca upstream tại revision cố định](https://github.com/vercel-labs/skills/blob/45961128e9e3ef2e3e7d4214bef9d4a1a3949bd6/tests/add-lock-write-failure.test.ts)

Đây là bằng chứng trên nguồn local và well-known cô lập. Phục hồi pin Git được đối chiếu tĩnh từ M0.1. Discovery, selection, loading và execution của client thuộc M4. Bộ test workspace `python3 -m unittest discover -s tests -v` đạt 4/4.

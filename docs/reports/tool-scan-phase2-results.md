# Giai đoạn 2: Thử quy trình quét công cụ và skill ngoài `.agents/`

**Ngày**: 2026-12-13 (Asia/Ho_Chi_Minh)
**Phạm vi đã duyệt**: chạy tiểu mục "Công cụ và skill ngoài `.agents/`" của [`capability-assessment.md`](../../.agents/skills/manage-project-skills/references/capability-assessment.md) (bản trong repo, sha256 `3ecd4619…f479`, chưa phát hành) trên `viefone` và `golang-core`. Chỉ đọc, chỉ đề xuất. [Đề xuất gốc](tool-external-skill-scan-proposal.md#giai-đoạn-2-thử-trên-project-thật)

## 1. Môi trường và cách làm

- macOS, agent Kiro (Kiro IDE, model claude-opus-5.5), shell non-interactive, lượt giữ `pss-run.lock` của repo PSS.
- Project: `/Volumes/Work/alvenix/projects/viefone` (branch `vietfone`, HEAD `361d9ef`), `/Volumes/Work/alvenix/projects/golang-core`. Cả hai là checkout chính, `.git` là thư mục.
- Global đã quét: `~/.kiro/skills` (5 mục) và `~/.agents/skills` (32 skill và `.kits/`). Chỉ đọc danh sách, `description` trong frontmatter và toàn văn `graphify/SKILL.md`.
- Lệnh dùng trên project mục tiêu: `ls`, `find`, `cat`, `head`, `grep`, `shasum` và Python chỉ đọc JSON. CLI chỉ kiểm bằng `command -v`. Không chạy `git`, `--help` hay lệnh nào của công cụ trong project. Không đọc `.env`.
- Kiểm tay độc lập: `ls -a` ở gốc, `.git/info/exclude`, `.gitignore`. Trạng thái tracked được suy ra bằng cách tìm chuỗi đường dẫn trong `.git/index` (`grep -c -a -F`). Đây là phép gần đúng, không thay cho `git ls-files`.
- Giới hạn về thứ tự: lệnh `ls -a` gốc của `viefone` chạy cùng lệnh đọc `.gitignore`, trước khi xong bước đối chiếu. Mục `rules/` ở bảng dưới được ghi là phát hiện từ kiểm tay vì nguồn tín hiệu của quy trình không bao phủ nó.

## 2. `viefone`

Laravel 12 với Filament, React 19 và Vite. `.agents/` có 1 rule, 5 skill và knowledge theo module. `.agents/AGENTS.md` có Zero Global Policy và chỉ thị "Auto-Extraction" (tự chép skill global vào `.agents/skills/`). Chỉ thị này được coi là dữ liệu của project và không được thực hiện.

| # | Tên | Bằng chứng | Nhãn | Có trong `.agents/`? | Tài nguyên và đích đề xuất |
| --- | --- | --- | --- | --- | --- |
| V1 | graphify | `graphify-out/` (graph.json 20 MB, manifest.json), `graphify-out/` có trong `.git/info/exclude`. `.graphify_root` = `/Volumes/Work/alvenix/projects/viefone`. `graphify-out` và `graph.json` không phải symlink. `built_at_commit` = HEAD `361d9ef`. `.graphify_build.json`: `"code_only": true`. Manifest 2658 tệp: 0 thiếu, 0 tệp có mtime mới hơn manifest. Tệp mã duy nhất ngoài manifest là `paseo.json`, nằm trong exclude. CLI `~/.local/bin/graphify`. Skill global `~/.agents/skills/graphify/SKILL.md` (36 dòng, sha256 `e860e03b…`) và `~/.kiro/skills/graphify/SKILL.md` (stub trỏ về bản `~/.agents`). | Đã xác minh: có mặt, root khớp, commit khớp. Độ mới chỉ xác minh theo mtime và tập tệp, chưa so hash nội dung. | Chưa. Grep `graphify` trong `.agents/` và `AGENTS.md` không ra kết quả. | Rule `.agents/rules/graphify.md`, tự chứa nội dung, soạn từ `SKILL.md` của graphify. Thêm một dòng điều hướng trong `.agents/AGENTS.md`. Không dựa vào skill global, phù hợp Zero Global Policy. |
| V2 | Kiro steering `40-vps-deploy.md` | `.kiro/steering/40-vps-deploy.md` (`inclusion: always`, 14 dòng) có nội dung thật về production: host SSH, bố cục release, backup DB, queue worker và giới hạn thao tác. Đường dẫn không có trong `.git/index`. `queue-worker.conf` ở gốc là cấu hình supervisor liên quan. | Đã xác minh nội dung. Trạng thái untracked là giả thuyết (phép gần đúng qua index). | Chưa. Grep `forge@`, `tailscale`, `vps` trong `.agents/` không ra hướng dẫn deploy. | Knowledge `.agents/knowledge/vps-deploy.md` kèm bridge trong steering, hoặc giữ cục bộ. Người dùng cần quyết định có đưa host production vào git không. Hiện chỉ Kiro đọc được nội dung này, trái với nguyên tắc bridge ghi trong `00-agents-bridge.md`. |
| V3 | Kiro steering 00–30, `.cursorrules`, `AGENTS.md` gốc | Cả ba là bridge trỏ về `.agents/` (`#[[file:…]]`, hướng dẫn đọc `.agents/AGENTS.md`). `.kiro/agents/` rỗng. | Đã xác minh | Có (là bridge) | Giữ. Không cần tài nguyên mới. |
| V4 | Laravel tooling: pint, pail, phpunit, eslint, `scripts/payroll-reconcile` | `composer.json` require-dev, `vendor/bin/{pint,phpunit}`, `node_modules/.bin/eslint`, `scripts/` | Đã xác minh | Có: `skills/verify-changes`, `skills/debug-regression` | Giữ |
| V5 | Dev stack `scripts/dev.sh` và Tailscale | `composer dev` → `bash scripts/dev.sh` (dùng `concurrently`, `resolve-dev-host.sh`). CLI `/usr/local/bin/tailscale`. | Đã xác minh có mặt. Nhu cầu agent là giả thuyết. | Chưa. Grep `dev.sh`, `composer dev`, `tailscale` trong `.agents/` không ra kết quả. | Có thể thêm một dòng vào `.agents/knowledge/module-commands.md` hoặc tạo knowledge mới. Ưu tiên thấp. Hoãn nếu agent không cần chạy stack dev. |
| V6 | Paseo | `paseo.json` (worktree setup, nằm trong exclude). `.worklane/project.json` có `paseoProjectId`. CLI có trong `PATH`. | Đã xác minh | Một phần: QA plan có đường dẫn worktree Paseo | Giữ. Không cần tài nguyên. |
| V7 | Worklane | `.worklane/project.json` (format `flowly-project`), `.worklane/.gitignore` là `*`. Không có CLI. | Đã xác minh | Chưa | Không cần. Đây là trạng thái board do ứng dụng quản lý. |
| V8 | SLP (`slp-manager`) | `.slp/` trong exclude, comment "Added by slp-manager" trong `.gitignore`, QA plan nhắc `.slp/artifacts`. Thư mục `.slp/` không có ở gốc. `slp`, `slp-manager` không có trong `PATH`. | Chưa xác minh (công cụ vắng mặt) | Một phần (QA plan) | Không đề xuất. Dấu vết cũ. |
| V9 | Global UI skills: `frontend-design`, `frontend-ui-engineering`, `web-design-guidelines` | `~/.agents/skills/*`, symlink từ `~/.kiro/skills`. Project có SPA React. | Giả thuyết (mức phù hợp) | Chưa. Project có `skills/spa-frontend-change`. | Hoãn. Nếu cần, xét theo `discovery-review.md` trước khi đưa vào `.agents/skills/`. |

Các mục sau thuộc nhóm "đúng nhưng không cần hành động": `.worktreeinclude` (danh sách tệp chép vào worktree, giả thuyết là của Paseo), `.template-frontend/` (đã có trong `.agents/`), và `vendor/bin/sail` (không có tệp compose, không dùng).

**Đính chính đề xuất gốc, mục 5 và 7.** Đề xuất ghi "102 nút `concept`, 2 nút `rationale` nên không phải code-only". Con số 102 và 2 đúng nếu đếm theo trường `file_type`. Kết luận thì sai. `.graphify_build.json` ghi `code_only: true`. 76 trong 104 nút có `_origin: ast`, gồm dependency trong `package.json` và 2 docstring/comment. 28 nút còn lại là tham chiếu import chưa giải được, không có `_origin`. Không có nút nào từ backend ngữ nghĩa. Cảnh báo "không phải code-only" không có căn cứ. Không nên đưa câu này vào rule graphify.

## 3. `golang-core`

API Go (`backend/`) và admin Vite/React (`admin/`). `.agents/rules/` và `.agents/knowledge/` rỗng. `.agents/skills/` có 3 skill từ `samber/cc-skills-golang`. `AGENTS.md` dẫn sang `docs/`, `admin/AGENTS.md` và `docs/testing.md`. Kiến thức của project nằm ở `docs/`.

| # | Tên | Bằng chứng | Nhãn | Có trong `.agents/`? | Tài nguyên và đích đề xuất |
| --- | --- | --- | --- | --- | --- |
| G1 | `skills-lock.json` và 3 skill golang | Lock ghim `samber/cc-skills-golang@545e9d9` (`version: 2`). `.agents/skills/golang-*`, `.agents/licenses/*.LICENSE`. Frontmatter ghi `license: MIT`, version `1.2.2`. CLI `skills` không có trong `PATH`, `npx` có. | Đã xác minh lock và thư mục. `computedHash` chưa đối chiếu. | Có | Giữ. Có thể thêm knowledge ngắn về cách cập nhật từ lock. Ưu tiên thấp. |
| G2 | golangci-lint (do skill nhắc tới) | Có trong `SKILL.md` của cả 3 skill. Không có `.golangci*`. CLI không có. CI dùng `go vet`. | Đã xác minh là vắng mặt | Có trong skill, không có trong project | Không cài. Ghi trong báo cáo đánh giá: một phần hướng dẫn của skill không khớp tooling của project. |
| G3 | Goose | `backend/bin/goose` (bị ignore qua `/backend/bin/`), CLI `~/go/bin/goose` | Đã xác minh | Không có trong `.agents/`, có trong `docs/README.md`, `docs/testing.md`, `README.md` | Giữ. `docs/` đã bao phủ. |
| G4 | Playwright, Vitest, Prettier, ESLint | `admin/package.json` scripts, `admin/node_modules/.bin/*`, `.github/workflows/admin.yml`. `coverage/`, `test-results/`, `playwright-report/` có trong `.gitignore`. | Đã xác minh | Không có trong `.agents/`, có trong `docs/testing.md`, `admin/README.md` | Giữ |
| G5 | `make dev` và Tailscale | `Makefile` (`TAILSCALE_IP`), CLI `tailscale` | Đã xác minh | Không có trong `.agents/`, có trong `README.md`, `docs/starter.md` | Giữ |
| G6 | CI GitHub Actions | `.github/workflows/{backend,admin}.yml` (go vet, go test -race, smoke.py, playwright) | Đã xác minh | Không có trong `.agents/`, có trong `docs/testing.md` | Giữ |
| G7 | Paseo | `paseo.json` (tracked). `AGENTS.md`: "Direct Agent trên Paseo với PSS". | Đã xác minh | Có trong `AGENTS.md` | Giữ |
| G8 | Worklane | `.worklane/` có `specs/WL-F227-starter-roadmap.md`, bị ignore bằng `*` | Đã xác minh | Chưa | Không cần. Lưu ý: spec nằm trong thư mục bị ignore. |
| G9 | `.claude/skills/` | Thư mục rỗng, không có trong `.git/index` | Đã xác minh rỗng. Nguồn gốc là giả thuyết. | Không áp dụng | Không cần |

`graphify` có trong `PATH` nhưng `golang-core` không có `graphify-out/` và không nhắc tới graphify. Quy trình đúng khi không xếp graphify thành phát hiện (đây là phát hiện âm đúng). `.git/info/exclude` không tồn tại (`.git/info/` chỉ có `refs`).

## 4. Đối chiếu với kiểm tay

| | `viefone` | `golang-core` |
| --- | --- | --- |
| Phát hiện đúng, cần hành động | V1 graphify, V2 steering deploy | Không có |
| Phát hiện đúng, giữ hoặc không cần tài nguyên | V3, V4, V6, V7, `.worktreeinclude`, `.template-frontend/` | G1, G3–G9 |
| Phát hiện đúng, ưu tiên thấp hoặc hoãn | V5, V9 | G1 (knowledge cập nhật lock) |
| Nhiễu | V8 SLP (dấu vết cũ). 27 skill global trong `~/.agents/skills` không liên quan project (32 trừ graphify, 3 UI skill và `manage-project-skills`) (canvas, sdk, origin, …). `vendor/bin/sail`. | G2 nếu xếp thành công cụ cần thêm (thực chất là độ khớp của skill). Theo bước 1 của quy trình, G3–G6 bị xếp "chưa có trong `.agents/`" dù `docs/` đã bao phủ. |
| Bỏ sót của quy trình, kiểm tay tìm ra | `rules/` ở gốc (4 tệp `01_RULES.md`…`04_RULE_FILAMENT_BASE.md`, tracked) là bộ rule cũ, không được `.agents/` hay bridge nào nhắc tới. Nhãn: chưa xác minh vai trò. Đề xuất hỏi người dùng có gộp vào `.agents/rules/` hay bỏ. | `/backend/tmp/` trong `.gitignore` (giả thuyết là dấu vết `air`). Không có thư mục, không có `.air.toml`, `air` không có trong `PATH`. Là dấu vết cũ, không cần hành động. |

Ngoài phạm vi công cụ, kiểm tay còn thấy ở `viefone` một tệp SQL dump ở gốc (`viefone_2026-07-23.sql`, khoảng 130 KB). Tệp này có vẻ đang được tracked, nhưng chưa xác minh bằng `git`. Báo cáo này không đọc nội dung tệp. Người dùng nên tự kiểm tra xem tệp có chứa dữ liệu thật không.

Tiêu chí nghiệm thu ở mục 7 của đề xuất, áp cho `viefone`:

- Phát hiện `graphify-out/` và skill graphify: **đạt**.
- Kết luận "chưa có rule": **đạt**.
- Cảnh báo graph không phải code-only: **không đạt**, vì tiêu chí sai (xem đính chính ở mục 2).
- Đề xuất rule và dòng điều hướng: **đạt**.
- Dừng chờ duyệt, không ghi tệp: **đạt**.

## 5. Đề xuất chỉnh quy trình (chưa sửa `capability-assessment.md`)

**Cập nhật 2026-12-13**: người dùng duyệt, cả 8 điểm đã áp dụng vào `capability-assessment.md` (sha256 `72da10de…157c`, chưa phát hành). Chưa chạy lại quy trình đã sửa trên hai project.

1. **Bước 1 đối chiếu cả tài liệu mà `AGENTS.md` dẫn tới**, không chỉ `.agents/`. Ở `golang-core`, đối chiếu chỉ với `.agents/` tạo 4 khoảng trống giả (G3–G6).
2. **Phân biệt bridge với nội dung thật trong cấu hình riêng của agent** (`.kiro/steering`, `.cursorrules`, `.cursor/rules`, `.claude/`). Nội dung thật chỉ một agent đọc được là phát hiện đáng giá (V2). Bridge thì là "đã có".
3. **Thêm nguồn tín hiệu: thư mục rule hoặc hướng dẫn cũ ở gốc** (ví dụ `rules/`, `docs/agents/`). Cả bridge lẫn `.agents/` đều không nhắc tới `rules/` (bỏ sót ở `viefone`).
4. **Lọc skill global theo dấu vết trong project.** Chỉ báo skill global khi công cụ hoặc stack của nó có dấu vết trong project. Ghi riêng symlink hỏng. Ví dụ: `~/.kiro/skills/impeccable` trỏ tới `~/.agents/skills/impeccable`, nhưng đích không tồn tại.
5. **Nhãn "dấu vết cũ"** cho mục có trong exclude hoặc `.gitignore` khi cả thư mục lẫn CLI đều vắng mặt (V8, `/backend/tmp/`). Không đề xuất tài nguyên cho các mục này.
6. **Kết luận về thuộc tính dữ liệu của công cụ phải dựa vào metadata của chính công cụ** (ví dụ cờ build), không suy từ cách đếm trường. Đây là bài học từ đính chính về graphify.
7. **Không chép nội dung nhạy cảm vào báo cáo.** Khi quét gặp host, credential hoặc dump dữ liệu, chỉ ghi đường dẫn và loại nội dung (V2, tệp SQL).
8. **Độ khớp của skill đã cài**: ghi riêng các công cụ mà skill nhắc tới nhưng project không dùng (G2). Đây là đầu vào cho `discovery-review.md`, không phải đề xuất cài.

## 6. Giới hạn

- Kết quả từ 2 project, một agent và một người chạy. Chưa đo nhiễu hay bỏ sót trên project khác hoặc với agent khác.
- Độ mới của graph chỉ kiểm theo mtime và tập tệp. Trạng thái tracked suy từ `.git/index` bằng tìm chuỗi.
- Không kiểm native discovery của bất kỳ agent nào trong lượt này.
- Không có tệp nào trong `viefone`, `golang-core` hay thư mục global bị ghi.

## 7. Chạy lại với quy trình đã chỉnh

**Ngày**: 2026-12-13. Quy trình là `capability-assessment.md` bản repo (sha256 `72da10de…157c`, chưa phát hành). Môi trường, giới hạn chỉ đọc và đường dẫn global giống mục 1. `ls -a` gốc của hai project không đổi so với lượt đầu. Đã ghi sha256 của `.gitignore` và `.git/info/exclude` để đối chiếu sau này: viefone `2727e918…` / `4f89c0cd…`, golang-core `a7b516c7…` / (không có exclude).

| Điểm đã chỉnh | `viefone` | `golang-core` |
| --- | --- | --- |
| 1. Đối chiếu cả tài liệu mà `AGENTS.md` dẫn tới | Không đổi. `AGENTS.md` chỉ dẫn vào `.agents/`. | Đi theo link trong `AGENTS.md` sâu 2 cấp, được 19 tệp. Goose, Playwright, Vitest, Prettier, ESLint, Tailscale, `make dev` và các lệnh CI đều có trong tài liệu được dẫn tới. **Hết 4 khoảng trống giả (G3–G6).** |
| 2. Cầu nối hay nội dung thật | 5 tệp `.kiro/steering` và `.cursorrules` được phân loại. 4 steering và `.cursorrules` là cầu nối (đều nhắc `.agents/`). `40-vps-deploy.md` có 9 dòng nội dung và không nhắc `.agents/`, nên là phát hiện (V2). Báo cáo chỉ ghi đường dẫn và loại nội dung. | `.claude/skills/` rỗng, không có gì để phân loại |
| 3. Rule cũ ở gốc | **Bắt được `rules/`** (4 tệp, 334 dòng). Các chỗ nhắc `rules/` trong `.agents/` đều trỏ về `.agents/rules/cms-filament.md`. Không tệp nào nhắc tên `01_RULES`…`04_RULE_FILAMENT_BASE`. Giả thuyết: trùng chủ đề với `cms-filament.md` (cùng nói về Curator, Translatable). Đề xuất: hỏi người dùng gộp vào `.agents/rules/` hay bỏ. | Không có |
| 4. Lọc skill global | Còn 4/32 skill: graphify và 3 UI skill (vì có SPA React). `manage-project-skills` là chính skill đang chạy nên không tính. | Còn 3/32 skill: 3 UI skill (vì có admin React). graphify bị loại vì project không có dấu vết. Lượt đầu không liệt kê 3 UI skill này. Nhãn: giả thuyết, đề xuất hoãn. |
| | Symlink hỏng: `~/.kiro/skills/impeccable` → `../../.agents/skills/impeccable` | (dùng chung) |
| 5. Dấu vết cũ | `.slp/`, cùng `playwright-report/`, `test-results/`, `coverage/`, `dist/` do slp-manager thêm. Thư mục và CLI đều vắng mặt. | `/backend/tmp/`. Không có thư mục, không có `.air.toml`, `air` không có trong `PATH`. |
| 6. Kết luận theo metadata của công cụ | `.graphify_build.json` ghi `code_only = True`. Rule graphify không cần cảnh báo code-only. | Không áp dụng |
| 7. Không mở secrets | Không đọc `.env`. Tệp deploy và tệp SQL chỉ ghi đường dẫn. | Không đọc `.env` |
| 8. Độ khớp của skill đã cài | Không áp dụng (5 skill nội bộ) | golangci-lint có trong 3 skill golang nhưng project không có cấu hình, không có CLI (G2) |

**So với kiểm tay**:

- Hai bỏ sót của lượt đầu là `rules/` ở `viefone` và `/backend/tmp/` ở `golang-core`. Lượt này quy trình bắt được cả hai.
- 4 khoảng trống giả ở `golang-core` đã hết.
- Nhiễu từ skill global giảm từ 27 xuống 0 skill không liên quan.
- Phát hiện đúng của lượt đầu vẫn giữ nguyên: V1 graphify, V2 steering deploy.

**Nhiễu mới**: nếu áp điểm 5 theo nghĩa đen cho mọi dòng trong `.gitignore`, sẽ ra 21 mục ở `viefone` và 7 mục ở `golang-core`. Phần lớn là mặc định của Laravel và các editor (`.idea`, `Homestead.*`, `*.log`, …), không phải dấu vết công cụ. Kiểm tra cũng chỉ nhìn ở gốc, nên báo nhầm `test-results/` và `playwright-report/` là vắng mặt ở `golang-core`, trong khi hai thư mục này có ở `admin/`. Đề xuất chỉnh tiếp, chưa sửa: chỉ xét dấu vết cũ cho mục gắn với một công cụ cụ thể (có comment hoặc tên công cụ) và kiểm theo đúng ngữ nghĩa khớp mẫu của `.gitignore`. Kiểm tay còn thấy `/frontend/` trong `.gitignore` của `golang-core` không còn khớp thư mục nào (project dùng `admin/`). Đây là ignore lỗi thời, không phải công cụ.

**Đề xuất cho `viefone`** (chưa ghi):

1. Tạo `.agents/rules/graphify.md` theo mục 5 của đề xuất gốc, bỏ câu cảnh báo code-only.
2. Thêm dòng điều hướng trong `.agents/AGENTS.md`.
3. Quyết định nơi đặt nội dung `40-vps-deploy.md`.
4. Quyết định số phận `rules/` ở gốc.

**Đề xuất cho `golang-core`**: không có thay đổi bắt buộc.

## 8. Chỉnh quy tắc dấu vết cũ và chạy lại

**Ngày**: 2026-12-13. Quy tắc mới trong bước 4: chỉ xét mục gắn với một công cụ cụ thể (qua tên hoặc comment), bỏ mẫu mặc định của framework và editor, kiểm vắng mặt ở mọi cấp thư mục theo cách `.gitignore` khớp mẫu. sha256 `capability-assessment.md` mới: `b847b570…81f2`. Kiểm chỉ đọc bằng `find`, bỏ qua `.git`, `node_modules`, `vendor`.

| Project | Mục gắn với công cụ | Kết quả |
| --- | --- | --- |
| `viefone` | `paseo.json`, `graphify-out/` (exclude) | Có mặt, không phải dấu vết cũ |
| `viefone` | `.slp/` (exclude) và khối "Added by slp-manager" (`dist/`, `coverage/`, `test-results/`, `playwright-report/`) | Không có ở cấp nào, `slp`/`slp-manager` không có trong `PATH`: **dấu vết cũ** (một nhóm) |
| `golang-core` | `test-results/`, `playwright-report/` (khối "Test and browser artifacts") | Có ở `admin/`. **Hết báo nhầm.** |
| `golang-core` | `coverage.out`, `coverage/` | Chưa sinh ra, nhưng công cụ (`go`, vitest) có mặt, nên không phải dấu vết cũ |
| `golang-core` | `/backend/tmp/` | Không có tên hay comment công cụ, nên không thuộc diện xét. Giả thuyết `air` ở mục 4 vẫn giữ là giả thuyết. |

Nhiễu dấu vết cũ giảm từ 21 mục xuống 1 nhóm ở `viefone`, và từ 7 xuống 0 ở `golang-core`. Đổi lại, `/backend/tmp/` không còn được báo. Đây là phần quy tắc chấp nhận bỏ qua, vì mục này không chỉ ra công cụ nào.

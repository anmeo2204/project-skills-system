# Real Project Pilot Onboarding — golang-core

**Onboarding PASS · AWAITING APPROVAL cho Global Management Skill.** Người dùng chấp nhận preflight tại `be526c1` với CONDITIONAL GO và duyệt tạo đúng ba vị trí workspace. Không chạy UAT-03, UAT-04 hoặc phát hành. [Preflight](real-project-pilot-preflight.md)

## Git baseline verification

| Mục | Bằng chứng |
| --- | --- |
| Canonical project root và Git common directory | `pwd -P` và `git rev-parse --show-toplevel` cùng trả checkout `golang-core` đã kiểm tra trong preflight. Absolute Git dir và common dir trùng nhau tại `<canonical-project-root>/.git`. `git worktree list --porcelain` liệt kê một worktree, gắn với `refs/heads/master`. Bản công khai dùng đường dẫn tương đối với checkout. |
| Branch, local HEAD và tracking ref | `master`, `HEAD` và `refs/remotes/origin/master` tại `05bbcc651f967cc71596286f2135124b7c920850`. |
| Remote HEAD | `git ls-remote --symref origin HEAD refs/heads/master` trả `HEAD → refs/heads/master` và cùng SHA `05bbcc651f967cc71596286f2135124b7c920850` cho cả hai. |
| Cùng checkout | Hai lần kiểm tra dùng cùng canonical root. Reflog của checkout ghi trực tiếp từ `6a800b4` sang `05bbcc6` bằng commit thêm roadmap lúc 12:37:41 ngày 2026-12-04 (+07:00), rồi tracking ref cập nhật bằng push lúc 12:37:52. Ref trước đó là `895cb76`. `git rev-list --count 895cb76..6a800b4` trả 142, khớp độ ahead lúc preflight. |
| Revision dùng cho pilot | Chọn `05bbcc6`. Parent trực tiếp là `6a800b40e704fd5d46b493b5c1cfb1537f9f2d77`. Diff chỉ thêm `docs/CMS-ROADMAP.md`. Admin tree `746df182ca4c1cf7ddea1b12d7b4489b1312291d` và Backend tree `742681576d6ef6e8c308e876c7024b7421805dbf` giống nhau ở cả hai revision. |
| Working tree | Sạch trước onboarding. Sau onboarding, `git status --porcelain --untracked-files=all` chỉ trả `?? AGENTS.md`. Hai thư mục mới rỗng được xác minh trực tiếp. HEAD và tracked diff không đổi. |

## Workspace onboarding và inventory

Dùng `tools/workspace.py` và `templates/AGENTS.md` có nội dung trùng baseline PSS `18aaeed`. SHA-256 của tool là `1da2a12c9b7472fa1164080a54c27feef92494009974082c9f173a169d93843a`. SHA-256 của template là `88740bee5605d7e293353012f231f53d5c1ef6e491058b4eebbe156f9bc184b3`. Giữ khóa độc quyền trong lúc ghi và kiểm tra. `AGENTS.md` giữ nguyên template rồi thêm ba reference, gồm `admin/AGENTS.md` cho task Admin, `.slp/standards/TEST_POLICY.md` trước khi chọn test và `docs/README.md` để tra theo chủ đề. Đã xác nhận các đích đều tồn tại.

| Vị trí | Trước | Initialize lần 1 | Sau và initialize lần 2 | Mode mới |
| --- | --- | --- | --- | --- |
| `AGENTS.md` | missing | created | present | 0600 |
| `.agents/` | present | present | present | |
| `.agents/skills/` | present | present | present | |
| `.agents/rules/` | missing | created | present, rỗng | 0755 |
| `.agents/knowledge/` | missing | created | present, rỗng | 0755 |

**Preservation PASS.** So sánh danh sách tương đối, loại, mode, SHA-256 nội dung từng file và đích symlink nếu có. Mỗi hàng dưới đây là SHA-256 của inventory đã sắp thứ tự, giống nhau trước, sau và sau lần initialize thứ hai. Inventory `.agents` loại hai thư mục mới đã liệt kê riêng, bao gồm toàn bộ skill SLP canonical.

| Phạm vi | Mục | SHA-256 inventory |
| --- | ---: | --- |
| `.agents` | 9 | `374c07c99697ecad926bb6c5520e931af53ab84dfce123f10a1dc2dfe8019a71` |
| `.claude` | 9 | `5d180952c466138f3dd656b515de340ea245eb94260ab1219360975e025400af` |
| `.slp` | 16 | `8ca81f9e356d7ac408913a5920166473e9ea210192b7918e21352ae66347b4cd` |
| `.github` | 4 | `d82c52c79fb01544cc61c71af1fff87ace5d6971528a47f93622819841f137f3` |
| `admin/AGENTS.md` | 1 | `45c906332f90c529952e0a5affd4d0a37930dc22284f240715f799a64788560e` |
| `admin/TEMPLATE_MAP.md` | 1 | `b6a6646ff22c3e9bcebca1974b7bec4faa7fcc07cdb214237ca49f8811f53ee9` |
| `docs` | 17 | `0f9331a31fb01e9d0cd177876b65d7a4dec3740605e1776e39e58a01a40fb006` |
| `backend/docs` | 3 | `139ef9988d1ac98b0109f9a776511cb170cd5508a694f84286b201a8cf3882d8` |
| `paseo.json` | 1 | `bdb6e9ff6cf864df56157396c4fe170c2e5af7b4d7a297e6d1031d219aa6bc11` |
| `.worktreeinclude` | 1 | `6203b21bdfb8a46662bf165f06b2b1ce874d1bafacc9146b44951b888863ae15` |
| `.gitignore` | 1 | `0f398c622a394485f9cf148d656396527c995aa709470f157f308f61d957473b` |

**Idempotency PASS.** `inspect → initialize → inspect → initialize → inspect` hoàn tất với cả năm mục `present` ở lần kiểm tra cuối. Lần initialize thứ hai không tạo gì. Checksum, mode, inode và mtime của ba mục mới giữ nguyên. SHA-256 của root `AGENTS.md` là `022971ecc4b7250a83d62f1248d95ab72d00442afa48098a4c6a57ad87cc7cd6`. Nếu rollback onboarding được duyệt, chỉ gỡ file mới khi hash vẫn khớp và gỡ hai thư mục nếu vẫn rỗng.

## Global Management Skill — kế hoạch chờ duyệt

**Đích duy nhất** là `~/.agents/skills/manage-project-skills/`. PSS repo tiếp tục giữ bản tác giả. `golang-core` chỉ tiêu thụ bản global sau khi được duyệt.

| Provider | Discovery evidence |
| --- | --- |
| Codex CLI/App Server | Tài liệu chính thức liệt kê `$HOME/.agents/skills` là USER. PSS M4 đã thấy một entry `manage-project-skills` scope `user` từ đường dẫn đó trong fixture HOME, rồi xác nhận nạp thân skill và chạy inventory. [Codex Skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [M4](M4-functional-verification.md) |
| Cursor CLI | Tài liệu Cursor được PSS UAT-01 ghi lại liệt kê `~/.agents/skills/` và `~/.cursor/skills/` cho user scope. URL Agent Skills hiện chuyển sang tài liệu Grok Build. Tài liệu chính thức về self-hosted worker còn ghi shared path đến được agent, với phạm vi worker riêng. G05 ALT-3 đã xác minh native catalog, loading và reuse CLI tại `~/.cursor/skills/`; shared `~/.agents/skills/` trên CLI local của pilot vẫn **Not verified**. Cursor Desktop Picker ngoài phạm vi. [Cursor Agent Skills](https://cursor.com/docs/context/skills) · [Tài liệu self-hosted](https://cursor.com/docs/cloud-agent/self-hosted/pool) · [UAT-01 G05/G06](UAT-01-cursor-g05-g06.md) · [G05 ALT-3](UAT-01-g05-alt3-step2.md) |

Nguồn cài pin ở PSS commit `18aaeedccf886e58c6dc28aa4981629f75b7311b`, thư mục `.agents/skills/manage-project-skills/`. Chỉ có hai tệp Markdown và không có script.

| Tệp tại đích | SHA-256 |
| --- | --- |
| `SKILL.md` | `0b551e30b4cb1f13d6b50746685a02cd07ebb2aebe27b680b68892067728eb93` |
| `references/discovery-review.md` | `25a90b7e641cd13df7752d4827c159df8522131e34e53101e4cb64631d55df46` |

1. **Conflict check.** Kiểm tra chỉ đọc lượt này không thấy thư mục đúng tên tại `golang-core/.agents/skills/`, `~/.agents/skills/`, `~/.cursor/skills/`, `~/.codex/skills/`, `~/.cursor/skills-cursor/` và `/etc/codex/skills/` trong phạm vi có tồn tại. Trước khi cài, kiểm tra lại symlink kể cả link gãy, realpath và quyền của thư mục cha, tên frontmatter trùng dưới tên thư mục khác và catalog các scope đang có trên cả hai runtime. Có đích hoặc entry trùng thì dừng để review ownership và provenance.
2. **Cài sau khi được duyệt.** Trích hai file từ object Git đã pin vào staging ngoài đường dẫn discovery, kiểm inventory và hash, sau đó đưa cả thư mục vào đúng đích bằng rename trên cùng filesystem dưới quyền ghi độc quyền. Dùng thư mục mode 0755, file mode 0644. Không tải package, sửa config, tạo link hay cài bản project-scope. Mở phiên mới sau khi kiểm tra hash tại đích.
3. **Phép thử tối thiểu sau phê duyệt.** Trên hai project fixture sạch không có skill cùng tên ở project-scope, xác định phiên bản/binary thật của Codex và Cursor, ưu tiên đường dẫn Cursor đã xác minh thay cho alias trên PATH. Trong mỗi runtime, lấy native catalog với filesystem search bị loại khỏi prompt, xác nhận đúng một mục user-origin từ shared path, rồi chọn skill có chủ đích và ghi trace đọc đúng `SKILL.md` cùng kết quả inventory chỉ đọc. Lặp lại ở fixture thứ hai để kiểm reuse. Dùng auth sẵn qua runtime nếu cần, có sandbox, không đọc hoặc chỉnh credentials. Nếu không lấy được catalog hay bằng chứng origin, giữ **Not verified**. Nếu đường dẫn chung không hoạt động, trình lại bằng chứng để quyết định trước khi thử đích khác.
4. **Update và rollback.** Trước update, review revision mới và hai hash, kiểm local edits, chụp bản cũ cùng mode ngoài discovery rồi thay toàn bộ thư mục trong cửa sổ ghi độc quyền. Chạy lại catalog và inventory. Rollback bằng cách phục hồi snapshot đã xác minh nếu đích từng tồn tại, hoặc gỡ đúng hai file và các thư mục do lượt cài tạo nếu lần cài đầu và hash vẫn khớp. Dừng nếu có nội dung mới của người dùng. Xác nhận lại catalog sau rollback.

## UAT-04 — Admin Users Pagination acceptance criteria

**Đã xác minh tĩnh trên `05bbcc6`.** `backend/internal/modules/identity/postgres/administration.go` giữ `TotalPages = 0` khi `Total = 0`. `admin/src/features/users/UsersList.tsx` hiển thị empty message và vẫn render pagination khi có response. Locale tiếng Anh định dạng `Page {{page}} of {{pages}}`, nên page 1 sẽ hiển thị `Page 1 of 0`. Chưa chạy repro bằng runtime hoặc test.

1. `/users` với quyền đọc và response thành công `items: [], page: 1, total: 0, total_pages: 0` vẫn hiển thị `No users found.` và tổng bằng 0. Không hiển thị navigation landmark phân trang, nút Previous/Next hoặc nhãn `Page 1 of 0`.
2. Với `total_pages > 0`, navigation và page label tiếp tục dùng số trang từ API. Previous bị chặn ở trang đầu, Next bị chặn từ trang cuối, hai nút vẫn bị chặn khi loading. Response rỗng do trang hiện tại vượt phạm vi và tổng số trang vẫn dương phải giữ Previous để quay lại.
3. Giữ hành vi reset về trang 1 khi đổi search/status. Phạm vi là `UsersList.tsx` và test trong `users.test.tsx`, giữ nguyên API, locale, dependency và database. Case regression phải đi qua route `/users` với mock fetch hiện có. Chạy focused Vitest và các Admin fast gates theo Test Policy sau khi được duyệt.

**Điểm dừng.** Onboarding đã xác minh. Chờ phê duyệt shared global installation và phép thử. Lượt này không cài skill, không ghi global, không thực hiện UAT-03/UAT-04 và không ghi Git vào golang-core.

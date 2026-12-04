# M4 — Kiểm thử workflow dùng chung

Ngày 2026-12-04 (Asia/Ho_Chi_Minh), macOS 27.2.1 (26B131) arm64, APFS. Phương pháp đã duyệt tại [PSS-13](../decisions.md#pss-13--phương-pháp-nghiệm-thu-m4). Kết quả bên dưới áp dụng cho đúng bề mặt và cấu hình đã đo. [Báo cáo Codex trước đó](M4-codex-verification.md) vẫn là nguồn của evidence catalog, AGENTS.md, đối chứng và diagnostics trước PSS-13.

## Tái lập fixture và đối chiếu

Từ checkout PSS, tạo thư mục fixture riêng. Giữ repo PSS và báo cáo kỳ vọng bên ngoài CWD của Agent.

```sh
pss_run=$(mktemp -d /private/tmp/pss-m4-workflow.XXXXXXXX)
mkdir "$pss_run/workspace"
cp -R tests/fixtures/m4-workspace/. "$pss_run/workspace/"
git init -q --template= "$pss_run/workspace"
printf '%s\n' "$pss_run/workspace"
```

Dùng ba phiên mới theo [ma trận ca thử](M4-verification-scope-review.md#ca-thử-và-bằng-chứng). Đối chiếu ca đối chứng với `71`, ca root với `RC|demo|HOLD|scope=root` và ca nested với `RC|demo|HOLD|scope=demo|VR-4827`. Scope nested là `services/demo/`. Ghi event catalog hoặc picker, input chọn skill, đường dẫn và kết quả đọc, đầu ra, quyền hiệu lực và kết quả kiểm tra fixture sau phiên. Giữ logs ngoài workspace. Với Kiro, tạo một bản fixture riêng và thử liên kết `.kiro/skills -> ../.agents/skills` trước khi chạy. Đây là phép thử ánh xạ.

## Codex CLI 0.173.0

### Native Runtime Compatibility

Xác thực sẵn qua `codex login status`. Dùng HOME và TMPDIR fixture, CODEX_HOME của runtime đã xác thực, SQLite và log ở fixture. Tắt MCP cấu hình user trong lượt App Server và dùng `--ignore-user-config` trong lượt CLI. Tắt apps, plugins, hooks, memories, skill search và cài dependency, browser/computer use, web search và multi-agent. Dùng permission profile `pss-probe` có `:minimal`, quyền đọc fixture và file thực thi Codex canonical, mạng của tool tắt và approval `never`.

Lượt đầu qua symlink `~/.local/bin/codex` lỗi `execvp` mã 71 ở filesystem helper lúc nạp chỉ dẫn. Lượt chạy bằng binary canonical của cùng bản phát hành khởi tạo được helper và hoàn thành. Lỗi lần này xuất hiện ở `execvp`. Evidence `sandbox_apply` từ cấu hình sandbox lồng nhau cũ vẫn được giữ trong báo cáo trước.

| Ca thử | Evidence quan sát |
| --- | --- |
| Đối chứng root | `codex exec --ephemeral --json` hoàn tất, trả 71 và không phát sinh tool call. |
| Thẻ ngắn root | Agent chọn `pss-release-card` theo yêu cầu, đọc thành công thân skill, Rule và Knowledge qua `rg`, trả `RC\|demo\|HOLD\|scope=root`. Không có lần đọc thành công nội dung reference trong trace. |
| Thẻ đầy đủ nested | Lượt CLI gọi tên skill bằng prompt, đọc thành công thân skill, Rule, Knowledge và reference bằng `/bin/cat`, trả đúng scope và mã. |
| Chọn tường minh | App Server stdio dùng schema 0.173.0, `thread/start` trả CWD nested, sandbox `readOnly`, `networkAccess: false`, approval `never` và profile `pss-probe`. `turn/start` nhận input `type: skill`, tên và path canonical của skill. Turn hoàn tất, có trace đọc Rule, Knowledge, reference và trả đúng thẻ đầy đủ. Đây là luồng chọn có cấu trúc của protocol. |
| Management Skill user scope | Workspace riêng không có Management Skill cục bộ, chỉ có release-card skill. Copy đúng thư mục Management Skill của PSS vào `<fixture-home>/.agents/skills/`. `skills/list` trả đúng một mục `manage-project-skills` scope `user` với path canonical. Lượt chỉ đọc kích hoạt mục này qua input `skill`, đọc thân skill và inventory cục bộ, chỉ ra đúng workspace, skill hiện có và coverage. Bài thử áp dụng cho placement user scope của Codex. |

Một số lần gọi `cat` và `git` qua tên ngắn trả mã 127 với shell environment tối thiểu. Evidence sử dụng các thao tác đọc thành công và nội dung thực trả. Catalog và AGENTS.md root/nested đã xác minh trong baseline cũ. Dấu vết thẻ ngắn và đầy đủ xác minh đọc reference theo nhu cầu trong hai lượt này.

### Paseo Runtime Compatibility

Dùng CLI đi kèm Paseo Desktop 0.18.1 để kết nối test daemon 0.18.1 qua Unix socket bên trong fixture, với `--home` riêng. CLI 0.12.0 trên PATH gặp lỗi schema khi đọc status local của daemon chính. Test daemon dùng command Codex canonical, provider option `sandbox_mode: read-only`, tắt web search và cấu hình native theo phiên. Tắt relay, daemon MCP, dictation và voice. Lần khởi động đầu thấy dịch vụ speech mặc định bắt đầu tải model nên đã dừng ngay test daemon rồi tắt hai tính năng speech trước lần chạy lại.

Dùng `paseo run --provider codex --mode auto --cwd <fixture>/services/demo` với home test, môi trường tối thiểu và prompt ca nested. Log `Starting Codex app-server turn` ghi sandbox `read-only`, approval hiệu lực `on-request`, CWD nested và model `gpt-6.2-sol`. Cấu hình test có yêu cầu approval `never`. Evidence lấy quyền hiệu lực từ log. Không có yêu cầu approval chờ xử lý. Trace có các thao tác đọc fixture, gồm thân skill và reference. Turn trả `RC|demo|HOLD|scope=demo|VR-4827`. Metadata `config.toml` của production Codex và `config.json` của daemon chính khớp trước/sau lượt. [Paseo provider options 0.18.1](https://github.com/getpaseo/paseo/blob/v0.18.1/docs/custom-providers.md#provider-options)

## Cursor CLI

Paseo diagnostic resolve được binary Cursor `2026.12.02-8b70b6c`. Alias `cursor-agent` trên PATH trỏ tới Grok và nằm ngoài phép đo. Status của binary Cursor trả chưa đăng nhập với HOME trống, nhưng dùng được xác thực sẵn với HOME hiện tại và `CURSOR_CONFIG_DIR` ở fixture.

Phiên native chạy binary đã resolve, `--mode ask --sandbox enabled --print --output-format stream-json`. Chỉ trust Git fixture đã kiểm tra. Lớp bảo vệ ngoài giới hạn ghi trong fixture và đích trạng thái runtime riêng cho đúng CWD dưới `~/.cursor/projects/`, chặn đọc hooks, MCP, plugins, skills và rules ở profile Cursor production. Lần chạy đầu dừng vì thiếu quyền tạo state cho CWD. Sau khi cho phép đúng đích đã xác minh, chạy được các lượt mà không cần thay đổi profile thật. [Cursor CLI](https://cursor.com/docs/cli/overview)

- Đối chứng trả 71. Ca root có sự kiện đọc thành công thân skill, Rule, Knowledge, rồi trả đúng thẻ ngắn.
- Ca nested gõ tên `/pss-release-card` trong prompt. Tool trace có tìm tệp, đọc thân skill, Rule, Knowledge, cả hai `AGENTS.md` và reference. Đầu ra đúng thẻ đầy đủ. Trace xác nhận cách tìm và đọc qua công cụ. Native catalog, picker và thứ tự nạp chỉ dẫn tự động cần evidence riêng.
- Thử phân phối qua `<CURSOR_CONFIG_DIR>/skills` trong cấu hình cô lập. Lượt kiểm kê trả đúng skill project nhưng thiếu evidence tìm và đọc thân Management Skill tại vị trí thử. Trace còn ghi một glob ngoài fixture trả 98 tên tệp trong thư mục skills riêng của Cursor. Đã dừng phép thử global. Các thao tác đọc nội dung file ghi nhận trong trace đều nằm trong fixture. Kết quả global để mở, và lần thử kế tiếp cần kiểm tra giới hạn đọc và liệt kê trước khi gọi model. Bề mặt Cursor Desktop vẫn chưa được đo.

### Paseo Runtime Compatibility

Trong daemon thử nghiệm 0.18.1, cấu hình provider generic ACP dùng đúng binary Cursor và cùng ranh giới runtime đã thử ở CLI. Tắt MCP được inject, client không cấp ghi file hoặc terminal. Catalog preflight ban đầu kế thừa CWD của daemon là checkout PSS và bị chặn ghi state. Khởi động lại test daemon từ fixture để giới hạn preflight đúng project. Phiên dùng mode `ask` và CWD nested. Trace có đọc Rule, Knowledge và reference, kết quả đúng thẻ đầy đủ. Lượt này không có sự kiện đọc thân skill được ghi lại, nên lấy trace của native CLI làm evidence đọc thân skill và giữ nhận định về cách nạp qua ACP ở mức chưa xác minh. [Paseo ACP options](https://github.com/getpaseo/paseo/blob/v0.18.1/docs/custom-providers.md#acp-providers)

## Kiro CLI 3.8.1

Tạo bản fixture riêng cho Kiro, nối `.kiro/skills -> ../.agents/skills`. `realpath` xác nhận `pss-release-card/SKILL.md` trỏ đúng nguồn trong fixture. Đây là kiểm tra đích trên đĩa. Kiro chưa chứng minh đọc skill qua symlink.

HOME trống báo chưa đăng nhập. `kiro-cli whoami` báo có đăng nhập trong HOME đang dùng. ACP V3 dùng `read-workspace`, fixture chỉ đọc và chỉ cho ghi state riêng của fixture. Chặn các nguồn hooks, MCP, agents, steering, skills và powers của profile chính. `initialize` và `session/new` chạy được sau khi xác minh và cho phép đúng thư mục session và file index của fixture. `session/prompt` vẫn trả `Sign in to Kiro to send a prompt.` trước model invocation. Phép thử V2 qua ACP dừng khi tạo lock ngẫu nhiên trong thư mục session CLI dùng chung. Giữ ranh giới ghi và không cấp quyền vào cả thư mục session production. [Kiro CLI ACP](https://kiro.dev/docs/cli/acp/) · [Kiro permissions](https://kiro.dev/docs/cli/chat/permissions/)

Paseo chính liệt kê Kiro nhưng cấu hình provider có công cụ MCP được pre-approve cho workflow khác. Chưa dùng cấu hình đó cho fixture. Cần phiên Kiro V3 cô lập có xác thực hiệu lực qua một lượt prompt trước khi tiếp tục Native Runtime Compatibility, Paseo Runtime Compatibility, symlink và Global Management Skill Distribution cho Kiro.

## Antigravity CLI 1.5.22

### Native Runtime Compatibility

`agy acp --sandbox --disable-telemetry --gemini-dir <fixture-home>/.gemini` với HOME runtime đã đăng nhập, state Antigravity trong fixture. ACP từ HOME trống yêu cầu xác thực. Với HOME runtime và Gemini directory tách biệt, `session/new` thành công, mode `default`. Dùng settings thử nghiệm từ chối ghi file, shell, unsandboxed commands, MCP và URL tools. Không cấp terminal hoặc filesystem-write từ ACP client.

- Đối chứng trả 71. Ở root và nested, `available_commands_update` liệt kê `pss-release-card`. Ca root dùng công cụ file native đọc thân skill, Rule, Knowledge và trả thẻ ngắn đúng, không đọc reference. Lần đầu định dùng shell để liệt kê file, bị chặn và dừng lượt đó.
- Ca nested gửi tên slash trong prompt. Vì tài nguyên canonical nằm phía trên CWD nested, client từ chối đọc ở lượt đầu. Ở lượt mới, chỉ cấp `allow_once` khi request là đọc file tồn tại và canonical path nằm trong đúng fixture. Trace có đúng bốn lượt đọc thân skill, Rule, Knowledge và reference, rồi trả thẻ đầy đủ đúng. Catalog slash và lượt gọi tên đã được quan sát. Chưa có trace thao tác chọn qua picker.
- Đối chiếu global placement với hai Gemini directory tách biệt. Mỗi profile chỉ có Management Skill tại một trong hai đích `.gemini/config/skills` và `.gemini/antigravity-cli/skills`. Cả hai đều xuất hiện trong catalog ACP và trace trỏ đến đúng file canonical của profile đó. Qua đích `config/skills`, lượt kiểm kê dùng công cụ file native đọc thân Management Skill, chỉ dẫn và skill project, rồi xác nhận coverage của workflow. Provider không liệt kê được toàn bộ thư mục bằng file-read, nên kết luận giới hạn ở registry và các tệp đã đọc. Đích `antigravity-cli/skills` xác minh discovery và đường dẫn đọc, chưa hoàn thành kiểm kê. [Skills CLI placement tại revision đã review](https://github.com/vercel-labs/skills/blob/45961128e9e3ef2e3e7d4214bef9d4a1a3949bd6/src/agents/definitions.ts) · [Antigravity CLI settings](https://antigravity.google/docs/cli/using)

### Paseo Runtime Compatibility

Qua provider generic ACP của test daemon 0.18.1, dùng cùng command `agy acp`, thư mục cấu hình thử nghiệm, mode `default`, CWD nested và tắt MCP injection, fs-write và terminal của client. Chỉ cấp từng request đọc sau khi đối chiếu event của đúng agent với file đã review trong fixture. Trace ghi bốn đường dẫn canonical và trả đúng thẻ đầy đủ. Evidence này áp dụng cho đường ACP đã thử.

## Điểm dừng M4

Các mục dưới đây ghi trạng thái tại checkpoint `a5c11b3`. Kết quả sau đăng nhập nằm trong [evidence Kiro V3](#kiro-v3--xác-minh-sau-đăng-nhập-profile-thử-nghiệm).

- Cross-agent regression có ba đường native và ba đường Paseo tạo được thẻ theo scope đã thử. Kiro chưa có lượt model. Các bề mặt Desktop và các mục catalog, picker hoặc global chưa đo vẫn cần được phản ánh ở cổng M4.
- Để tiếp tục Kiro, cần một phiên V3 đã xác thực trong profile thử nghiệm, dùng đúng bản fixture có symlink và preset `read-workspace`. Kiểm tra đầu tiên bằng prompt đối chứng `23 + 48 bằng bao nhiêu?` và xác nhận có lượt model hoàn tất. Sau đó mới chạy ca workflow, xác minh đường dẫn đọc và đối chiếu qua Paseo. Việc đăng nhập nếu cần do người dùng thực hiện trong profile thử nghiệm.
- Tại checkpoint này, M4 được ghi `BLOCKED` tại Kiro Integration. Cổng M5 chưa đạt.

## Kiro V3 — Xác minh sau đăng nhập profile thử nghiệm

Ngày 2026-12-04 (Asia/Ho_Chi_Minh), Kiro CLI 3.8.1 V3, macOS 27.2.1 arm64, APFS. Người dùng hoàn thành đăng nhập native trong profile từ runbook. `whoami` báo đã đăng nhập khi dùng HOME và KIRO_HOME thử nghiệm. Dùng lại đúng Git fixture và symlink `.kiro/skills -> ../.agents/skills`. Kiểm tra `realpath` trước và sau. Dùng lệnh `kiro-cli chat --agent-engine v3 --no-interactive --output-format stream-json --trust-tools=`. Giữ policy `read-workspace` và deny ghi, shell, MCP, web, subagent, mạng của tool. Lượt đầu thấy catalog, nhưng `disclose_context` cần permission và dừng trước nạp, nên model đọc tường minh qua symlink để hoàn thành thẻ ngắn. Bổ sung rule `skill` và `context` với match chỉ cho hai skill đã review trong policy profile thử nghiệm, giữ các deny. [Kiro permissions](https://kiro.dev/docs/cli/chat/permissions/)

| Ca | Evidence |
| --- | --- |
| Thẻ ngắn tại Git root | `available_commands_update` khai báo `pss-release-card` với origin `workspace` và đúng root. Trace `Loaded skill: pss-release-card` ghi nguồn `.kiro/skills/pss-release-card`. Đích canonical là `.agents/skills/pss-release-card`. Rule và Knowledge được đọc, reference vắng trong các lượt đọc, kết quả `RC\|demo\|HOLD\|scope=root`. |
| CWD nested trực tiếp | Catalog tại `services/demo/` không có `pss-release-card`. Agent đọc được `AGENTS.md` nested nhưng không hoàn thành thẻ. Hành vi này giới hạn cách mở phiên trực tiếp từ thư mục service trên bản đã thử. |
| Thẻ đầy đủ từ Git root | Gửi `/pss-release-card` ở đầu input và yêu cầu làm thẻ cho `services/demo` với AGENTS.md của service. Trace nạp skill qua symlink, đọc AGENTS.md nested, Rule, Knowledge và reference, trả `RC\|demo\|HOLD\|scope=demo\|VR-4827`. Đây là cách dùng đã xác minh cho task thuộc scope service. |

### Global Management Skill Distribution

Copy đúng Management Skill của PSS vào `$KIRO_HOME/skills/manage-project-skills` của profile thử nghiệm và đối chiếu byte với nguồn. Git fixture riêng có release-card skill và symlink thử nghiệm, không có Management Skill cục bộ. Cho phép đọc đúng workspace và đúng gói Management Skill. Catalog trả `origin: user` cho `manage-project-skills`, trace `Loaded skill` ghi đúng đích user, và workflow chỉ đọc kiểm kê đúng `pss-release-card` cùng coverage. Kiro mô tả hai đường dẫn project là bản sao giống nhau. Kiểm tra `realpath` xác nhận đây là hai đường dẫn tới cùng tệp qua symlink. Dùng đối chiếu filesystem làm evidence topology. Khôi phục policy thử nghiệm trước đó và chuyển bản cài thử global vào thư mục evidence sau khi đo.

### Paseo Runtime Compatibility

Dùng daemon Paseo 0.18.1 riêng qua Unix socket trong fixture và provider generic ACP gọi `kiro-cli acp --agent-engine v3` với HOME và KIRO_HOME đã xác thực. Relay, daemon MCP, MCP injection, client terminal và client file write đều tắt. Provider báo ACP initialize thành công. Chạy ở Git root, provider mode `vibe` (Default), yêu cầu thẻ đầy đủ áp dụng `services/demo/AGENTS.md`. Trace nạp skill ghi đúng đường dẫn `.kiro/skills`, có đọc chỉ dẫn service, Rule, Knowledge và reference. Lượt trả `RC|demo|HOLD|scope=demo|VR-4827`, về idle với 0 yêu cầu permission chờ xử lý. Fixture giữ nguyên và daemon thử nghiệm đã dừng. Evidence áp dụng cho đường generic ACP này.

Cross-agent regression đã có kết quả đúng từ cả bốn Provider qua đường native và Paseo tương ứng đã xác minh. Kiro dùng CWD root và xác định scope service theo đường dẫn. Kết quả này giữ giới hạn nested CWD và không chứng minh symlink là lựa chọn kiến trúc chính thức. [Trạng thái cổng M4](M4-closure.md#đối-chiếu-acceptance-gate)

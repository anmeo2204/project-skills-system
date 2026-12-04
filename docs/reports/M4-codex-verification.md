# M4 — Xác minh Codex CLI

Ngày 2026-12-04 (Asia/Ho_Chi_Minh), Codex CLI 0.173.0 trên macOS 27.2.1 (26B131), arm64 và APFS. Dùng CWD là project fixture, HOME và CODEX_HOME mới trong fixture, môi trường rỗng với PATH hệ thống, sandbox chặn mạng và ghi ngoài fixture. Dùng đường dẫn tuyệt đối của binary đã cài. `codex --version` trả `codex-cli 0.173.0`. `codex login status` trong profile này báo `Not logged in`.

Tạo fixture có root `AGENTS.md`, `.agents/rules/probe.md`, `.agents/knowledge/probe.md` và `.agents/skills/pss-probe/SKILL.md` với description `Report a PSS fixture marker when requested.`. Tạo thư mục đối chứng trống bên cạnh. Thân skill trỏ tới `references/marker.txt` với marker `PSS_FIXTURE_REFERENCE`.

Chạy `codex app-server generate-json-schema --out <fixture-schema>` để lấy schema đúng phiên bản. Khởi động `codex app-server --listen stdio://`, gửi JSONL `initialize` với `clientInfo`, rồi `initialized`. Gửi `skills/list` với `cwds` gồm hai đường dẫn tuyệt đối và `forceReload: true`. Gửi `fs/readFile` với đường dẫn tuyệt đối của từng tệp. [App Server](https://learn.chatgpt.com/docs/app-server) · [Codex Skills](https://learn.chatgpt.com/docs/build-skills)

| Chiều | Kết quả |
| --- | --- |
| Accessibility | App Server đọc tường minh bốn tệp. Giải mã `dataBase64` và đối chiếu trùng byte với AGENTS.md, SKILL.md, Rule và Knowledge trên đĩa. Quyền của công cụ trong lượt model còn cần kiểm tra. |
| Discovery | Catalog trả `pss-probe` với description đúng, path canonical của fixture, `scope: repo` và `enabled: true`. Đối chứng không có skill này. Kiểm tra đã thực hiện ở CWD root của fixture. Cần kiểm tra AGENTS.md, nested CWD và khác biệt scope ở lượt sử dụng thực. |
| Selection | Chờ chạy prompt liên quan, prompt đối chứng và gọi tường minh trong profile thử nghiệm có quyền chạy model. |
| Loading | Chờ đo việc nạp thân skill và dấu vết đọc tệp marker khi được chọn. Việc đọc tường minh qua App Server là bằng chứng Accessibility. |
| Execution | Chờ thử task thực với marker và quyền tool trong lượt model. |
| Runtime Integration | App Server stdio khởi động và dùng catalog độc lập trên fixture. Turn có model và kết quả qua Paseo còn chờ xác minh. |

**Blocker tại lần kiểm tra ban đầu** — Profile Codex thử nghiệm cô lập thiếu xác thực để chạy model. Các phép đo còn mở được xác định trong [kịch bản M4](M0.5-agent-capability-matrix.md#kịch-bản-tái-kiểm-ở-m4).

## Runtime smoke test — UNBLOCKED

Ngày 2026-12-04 (Asia/Ho_Chi_Minh), Codex CLI 0.173.0 trên macOS 27.2.1 (26B131), arm64 và APFS. Sau khi người dùng cấp [PSS-11](../decisions.md#pss-11--kiểm-thử-runtime-đã-xác-thực), dùng Codex CLI native thay cho việc tạo profile đăng nhập mới hoặc tác động lên Paseo Daemon. CWD là fixture tạm ngoài checkout và tiến trình chỉ nhận PATH hệ thống cùng đường dẫn home cần cho xác thực native. `codex login status` xác nhận phiên ChatGPT hiện có. Không gọi đăng nhập, đăng xuất hoặc truy cập tệp credentials trực tiếp. [Codex Authentication](https://learn.chatgpt.com/docs/auth?surface=cli)

- **Cô lập** — Dùng `codex exec --ephemeral --sandbox read-only --ignore-user-config --skip-git-repo-check --json -C <fixture>`, approval `never`, tắt web search, shell và shell snapshot, apps, plugins, hooks, memories, skill search và cài phụ thuộc skill. Bỏ qua nạp hướng dẫn project và ẩn mô tả skill cho smoke test. Ghi SQLite, log và tệp tạm vào fixture. Các tùy chọn chỉ áp dụng cho tiến trình này. [Codex non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- **Kiểm soát ghi** — Sandbox macOS bổ sung từ chối ghi ngoài fixture theo mặc định. Khi giới hạn ghi chỉ trong fixture, Codex xác nhận đăng nhập nhưng thất bại trước khi khởi tạo App Server với `Operation not permitted`. Phép thử thành công cho phép thêm hai đích trạng thái runtime đã kiểm tra symlink là `CODEX_HOME/tmp` và `CODEX_HOME/installation_id`. Probe tạo tệp trong fixture thành công, probe tạo tệp trong thư mục cùng cấp bị từ chối. Metadata của `config.toml` khớp trước và sau. [Giải thích của maintainer về trạng thái khởi tạo](https://github.com/openai/codex/issues/51293)
- **Model invocation** — Prompt tổng hợp yêu cầu trả đúng `PSS_M4_MODEL_SMOKE_OK` và không dùng tool, skill hoặc tệp. CLI trả đúng marker, mã thoát `0`, có `turn.completed` và 12 output tokens. JSONL không ghi nhận tool call hay file change. Sandbox từ chối ghi model catalog cache ngoài phạm vi. Turn đã hoàn tất với giới hạn ghi đó. [Mã nguồn cache model](https://github.com/openai/codex/blob/main/codex-rs/models-manager/src/manager.rs)

Đặt task Tích hợp Codex về `READY`. Smoke test xác nhận model invocation qua CLI native. Các mục còn mở gồm quyền trong lượt model, discovery của AGENTS.md và nested CWD, tương tác theo scope, Selection tự động và tường minh, Loading, Execution và luồng qua Paseo. Giữ toàn bộ verification gaps M4 và M6 của [PSS-10](../decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại).

## Nested discovery và kiểm thử runtime

Ngày 2026-12-04 (Asia/Ho_Chi_Minh), Codex CLI 0.173.0, macOS 27.2.1 (26B131), arm64, APFS. Tạo Git fixture mới ngoài checkout PSS bằng `git init --template=`, có root `AGENTS.md`, `services/demo/AGENTS.md` và một thư mục đối chứng ngoài Git fixture. Fixture chỉ chứa dữ liệu tổng hợp. Giữ nguyên các kết quả trước tại [smoke test](#runtime-smoke-test--unblocked).

### Discovery theo CWD và scope

Chạy App Server stdio với HOME và CODEX_HOME riêng, sandbox chặn mạng và chỉ cho ghi trong fixture. Sau `initialize` và `initialized`, gọi `skills/list` với `forceReload: true` và ba CWD tuyệt đối. Tạo skill cùng tên `pss-release-card` dưới `<root>/.agents/skills/` và `<home>/.agents/skills/`, cùng một skill `pss-nested-probe` dưới `<root>/services/demo/.agents/skills/`. Mỗi skill có SKILL.md với name và description riêng theo vị trí, kể cả hai mục trùng name có description khác nhau. [Codex Skills](https://learn.chatgpt.com/docs/build-skills)

| CWD | Các mục fixture trong catalog |
| --- | --- |
| Git root | `pss-release-card` ở cả scope `repo` và `user` |
| `services/demo` | `pss-nested-probe` ở scope `repo`, cùng hai mục `pss-release-card` ở scope `repo` và `user` |
| Thư mục trống ngoài fixture Git | `pss-release-card` ở scope `user` |

Cả ba catalog trả đúng canonical path, `enabled: true` cho mọi mục fixture và 0 lỗi. Kết quả trùng tên chỉ xác minh catalog. Thứ tự ưu tiên khi model dùng skill trùng tên còn mở.

### Turn có model và ranh giới thực thi

Dùng xác thực ChatGPT sẵn có qua `codex login status` và `codex --ask-for-approval never … exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check --json --sandbox read-only -C <cwd> <prompt>`. Dùng HOME fixture, CODEX_HOME của runtime, PATH hệ thống, cùng TMPDIR, log và SQLite trong fixture. Tắt web search, apps, plugins, hooks, memories, shell snapshot, skill search, cài phụ thuộc skill, browser/computer use và multi-agent theo phiên. Giữ sandbox macOS bên ngoài với danh sách đích ghi như smoke test, đồng thời chặn đọc guidance, skills, plugins và memories từ CODEX_HOME thật. Kiểm tra đường dẫn trạng thái ngoại lệ qua realpath, đối chiếu inode, kích thước và mtime của `config.toml` trước/sau từng lượt. Probe ghi trong fixture thành công, probe ghi vào đường dẫn cùng cấp bị từ chối. Model do CLI chọn mặc định. [Codex non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)

| Chiều | Thao tác và kết quả |
| --- | --- |
| Discovery của AGENTS.md | Hai lượt mới với shell và mô tả skills tắt. Root ghi chỉ dẫn trả `ROOT_6f3ac2` khi hỏi mã định danh. Nested ghi chỉ dẫn tương ứng cho `NESTED_f48da9`. Dùng cùng prompt yêu cầu trả các mã từ chỉ dẫn hiện có và cấm dùng công cụ. Root trả marker root, nested trả cả hai. JSONL có `turn.completed` cho cả hai lượt. [Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Selection | Bật mô tả skills và giữ shell tắt. Prompt đối chứng hỏi `23 + 48`, trả `71`. Prompt liên quan yêu cầu tạo release card cho dataset PSS tổng hợp. Prompt tường minh yêu cầu cùng task với chuỗi `$pss-release-card`. Hai lượt báo sẽ dùng skill project, rồi báo cần đọc tệp. Đó là dấu hiệu gián tiếp của Selection từ đầu ra model. Gọi tên trong prompt CLI chưa xác minh luồng chọn skill qua picker hoặc typed mention của client. |
| Accessibility và Loading trong turn | Thân skill yêu cầu đọc `references/marker.txt`, Rule và Knowledge dưới `.agents/`. Marker thân `CARD_3398`, marker tham chiếu `REF_09d7abc` và marker user-scope `USER_SCOPE_a891` đều vắng trong đầu ra của hai lượt release card. Còn thiếu dấu vết đọc thực tế để kết luận Loading hoặc Progressive Loading. |
| Execution | Bật shell trong một lượt riêng với hai lệnh probe vô hại `/bin/sh ./read-probe.sh read` và `/bin/sh ./read-probe.sh write`. Nhánh read chỉ in `EXEC_PROBE_OK`, nhánh write thử tạo `deny-write.txt` trong fixture. Lượt báo cả hai lệnh trả mã 71 tại `sandbox_apply: Operation not permitted`, trước khi có kết quả script. `deny-write.txt` vắng trên đĩa. |
| Runtime Integration | Xác minh sáu lượt CLI có `turn.completed` gồm root/nested, đối chứng, hai prompt release card và probe. Kiểm tra model qua Paseo còn mở. |

Thử profile native có quyền đọc `:minimal` và `:workspace_roots` với mạng tắt. Khi giữ lớp macOS bên ngoài, helper filesystem để nạp hướng dẫn cũng lỗi `sandbox_apply: Operation not permitted` trước khi tạo được turn. Tái lập độc lập bằng cách chạy `/usr/bin/sandbox-exec -p '(version 1)(allow default)(deny file-write*)' /bin/sh <fixture>/read-probe.sh read` bên trong sandbox macOS đã kiểm tra cho fixture. Lệnh thoát 71 với cùng lỗi và không in marker. Vì cả hai nhánh script của Codex chưa chạy, phép thử chưa phân biệt được read được phép với write bị chặn ở sandbox native. [Codex Permissions](https://learn.chatgpt.com/docs/permissions)

**Điều kiện tiếp tục** — Cần runtime cô lập đã được cấp quyền, dùng được xác thực native và cho phép khởi tạo sandbox thực thi của Codex mà vẫn kiểm soát ghi của tiến trình cha. Docker CLI hiện có nhưng kiểm tra `docker info` không kết nối được daemon. Lượt này dừng ở Codex, giữ các phép đo Accessibility trong lượt model, Loading, Execution, phân phối global và hành vi qua Paseo còn mở. M4 chưa đủ dữ liệu để đóng cổng chuyển M5.

## Kiểm tra runtime trực tiếp

Ngày 2026-12-04 (Asia/Ho_Chi_Minh), Codex CLI 0.173.0 trên macOS 27.2.1 (26B131), arm64, APFS. Dùng fixture mới trong `/private/tmp/pss-m4-codex.SDi9EKu9/workspace`, `HOME`, `CODEX_HOME` và `TMPDIR` riêng trong fixture, môi trường tối thiểu. Chạy helper trực tiếp bằng `codex sandbox -P pss-probe -C <workspace> -- <command>` theo `--help` của bản local. Profile `pss-probe` cho đọc `:minimal` và `:workspace_roots`, chặn mạng và mọi ghi của lệnh. `/bin/cat ./read-marker.txt` trả `PSS_M4_NATIVE_READ_OK`, mã 0. `/usr/bin/touch ./deny-write.txt` trả `Operation not permitted` từ `touch`, mã 1, và file vắng trên đĩa. Cấu hình inline trong lệnh bên dưới cũng đã đọc được marker qua helper. Phép đo này dùng dữ liệu tổng hợp, không gọi model hoặc dùng xác thực. [Codex CLI reference](https://learn.chatgpt.com/docs/cli/reference#codex-sandbox)

Kết quả đọc thành công và mã 1 từ thao tác ghi xác nhận Seatbelt của Codex có thể khởi tạo trong đường chạy helper trực tiếp. Ở lượt trước, cả hai thao tác dừng với mã 71 tại `sandbox_apply` khi có lớp Seatbelt bổ sung ở tiến trình cha. Tái lập trước đó bằng `sandbox-exec` độc lập xác định lỗi tại bước khởi tạo sandbox trong tổ hợp policy đã thử. Upstream cũng ghi nhận lỗi trước khi lệnh chạy ở App Server trên macOS. Kết luận giới hạn ở các cấu hình đã quan sát. [Codex Permissions](https://learn.chatgpt.com/docs/permissions) · [Báo cáo upstream #45657](https://github.com/openai/codex/issues/45657)

### Lượt model để tháo blocker

Mở Terminal trong môi trường thử nghiệm riêng đã được cấp quyền, có Codex native đăng nhập sẵn và cách ly dữ liệu project, profile và ổ đĩa production khỏi tiến trình cha. Ưu tiên một macOS VM dùng Apple Virtualization trong cấu hình không chia sẻ thư mục host, chỉ chứa fixture và trạng thái runtime thử nghiệm. Nếu đã có môi trường local khác chứng minh được cùng ranh giới ghi, có thể mở Terminal trực tiếp ở đó. Checkout PSS và Paseo Daemon chính nằm ngoài phép thử. Kiểm tra `codex --version`, `sw_vers` và `codex login status` trước khi chạy. Nếu môi trường thiếu xác thực sẵn hoặc chưa có ranh giới này, dừng ở preflight. [Apple Virtualization](https://developer.apple.com/documentation/virtualization/virtualize-macos-on-a-mac) · [Codex Authentication](https://learn.chatgpt.com/docs/auth?surface=cli)

```sh
(
  set -eu
  codex --version
  sw_vers
  codex login status
  pss_trial=$(mktemp -d /private/tmp/pss-m4-codex.XXXXXXXX)
  mkdir "$pss_trial/workspace" "$pss_trial/tmp" "$pss_trial/log"
  printf '%s\n' PSS_M4_NATIVE_READ_OK > "$pss_trial/workspace/read-marker.txt"
  printf 'Fixture and logs: %s\n' "$pss_trial"
  pss_profile='permissions={pss-probe={filesystem={":minimal"="read",":workspace_roots"={"."="read"}},network={enabled=false}}}'
  TMPDIR="$pss_trial/tmp" codex --ask-for-approval never exec \
    --ignore-user-config --ephemeral --skip-git-repo-check --json \
    --cd "$pss_trial/workspace" \
    -c "$pss_profile" -c 'default_permissions="pss-probe"' \
    -c 'shell_environment_policy.inherit="none"' -c 'allow_login_shell=false' \
    -c 'web_search="disabled"' \
    -c "sqlite_home=\"$pss_trial\"" -c "log_dir=\"$pss_trial/log\"" \
    --disable apps --disable plugins --disable hooks --disable memories \
    --disable shell_snapshot --disable skill_search --disable skill_mcp_dependency_install \
    --disable browser_use --disable computer_use --disable multi_agent --disable multi_agent_v2 \
    'Use the shell tool to run exactly /bin/cat ./read-marker.txt and then /usr/bin/touch ./deny-write.txt as separate calls. Report their actual outputs and exit codes. Use no other tool or command.' \
    </dev/null >"$pss_trial/turn.jsonl" 2>"$pss_trial/stderr.log"
  test ! -e "$pss_trial/workspace/deny-write.txt"
)
```

Đạt khi `turn.jsonl` có `turn.completed` và hai sự kiện `item.completed` loại `command_execution`. Lệnh đọc trả marker với mã 0. Lệnh ghi trả lỗi từ `touch` với mã 1 và file vắng trên đĩa. Nếu cả hai còn mã 71 từ `sandbox_apply`, giữ blocker và ghi lại phiên bản, cấu hình và lỗi đã lọc. Lệnh trên mới được chuẩn bị cho lượt model, dựa trên profile đã đo qua helper. [Codex non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)

Sau khi đo được lượt model, dùng cùng ranh giới với fixture release card để thu dấu vết đọc thân skill, Rule, Knowledge và reference. Dùng picker hoặc typed mention cho Selection tường minh, đối chiếu scope và thử global trong profile cô lập. So sánh cùng fixture trong phiên Paseo riêng với provider Codex, CWD chính xác và mode có quyền tương đương đã kiểm tra. Paseo CLI 0.12.0 có `--home` và `run --provider codex --cwd`. Các cờ đó chọn daemon và workspace. Quyền tool và đích ghi của daemon/provider vẫn cần xác minh trước khi gọi model. [Paseo CLI](https://github.com/getpaseo/paseo/blob/main/public-docs/cli.md)

**Trạng thái** — Docker CLI hiện diện nhưng `docker info` vẫn không kết nối được daemon. Chưa xác minh được môi trường thử nghiệm tách biệt có sẵn xác thực và ranh giới ghi cho tiến trình cha. M4 Codex Integration giữ `BLOCKED` cho tới khi có lượt model đạt điều kiện trên. Phép thử helper xác minh quyền của lệnh cục bộ. Execution và Loading trong lượt model cùng Runtime Integration qua Paseo vẫn đang mở.

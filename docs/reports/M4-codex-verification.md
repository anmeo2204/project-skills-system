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

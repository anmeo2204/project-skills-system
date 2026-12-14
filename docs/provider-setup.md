# Hướng dẫn cài đặt và sử dụng theo Provider

PSS giữ một nguồn tại `.agents/` và `AGENTS.md`. Đích Skill riêng theo provider cần bằng chứng runtime về sự cần thiết và phê duyệt tường minh. Chi tiết chung trong [User Guide](user-guide.md) và [Compatibility Backlog](reports/compatibility-backlog.md).

## Bước chung cho mọi Provider

1. `python3 tools/workspace.py initialize /path/to/project`
2. (Tuỳ chọn) cài Management Skill project-scope sau khi đã review nguồn và duyệt các đích ghi theo [Skill Lifecycle](skill-lifecycle.md):
   `npx skills@1.10.0 add <reviewed-source> --skill manage-project-skills --agent <provider> --yes`
3. Mở agent tại **Git root** của project.
4. Đọc `AGENTS.md`, rồi Skills/Rules/Knowledge theo nhu cầu.

Gỡ skill project: `npx skills@1.10.0 remove manage-project-skills --yes` trong phạm vi đã duyệt.

## Codex

- Đích skill project: `.agents/skills/` (đọc trực tiếp đã xác minh ở M4).
- User-scope Management Skill: đã kiểm kê trong M4.
- Chạy task tại root hoặc nested theo scope `AGENTS.md`.
- Evidence: [M4 Codex](reports/M4-codex-verification.md).

## Grok Build CLI

- Trên máy rà soát ngày 2026-12-14, Paseo daemon `0.21.3` báo provider `grok` khả dụng. Cấu hình đã kiểm dùng `~/.local/bin/grok agent stdio` với `options.auto_accept=true`. Mục provider `cursor` đã được gỡ khỏi cấu hình máy này.
- Môi trường đo là macOS 27.2.1 arm64, Grok Build CLI `2.0.21 [unified]`. Chạy `grok inspect` từ Git root và kiểm `Project trusted`, mục `Project Instructions` và nguồn của skill. Tại Git root PSS, lần kiểm duy nhất ghi `trusted: yes`, chỉ dẫn `AGENTS.md` dưới tên `Agents.md` và `manage-project-skills` có nguồn `project`. Tại thư mục tạm trống, một lần `inspect` ghi skill cùng tên có nguồn `user`.
- Trên Git fixture trong `/tmp` chưa có trong `~/.grok/trusted_folders.toml`, mỗi lần `inspect` ở root và thư mục con đều ghi `trusted: no`. Cả chỉ dẫn project lẫn hai skill đối chứng (có và không có `paths:`) đều vắng. Một probe `grok/grok-4.7` qua Paseo `0.21.3`, mode Ask tại root, trả token chỉ dẫn `NONE` và cả hai skill `MISSING` từ ngữ cảnh phiên. Nhật ký máy đo lưu tại `~/.local/share/ai-tools/backups/ponytail-paseo-20261213-172833/evidence.md`, mục Lượt 11.
- Cùng ngày, fixture `/private/tmp/pss-grok-trusted-20261214` được ghi `trusted = true` cho đúng thư mục đó. `grok --trust` không có TTY nên thoát `Device not configured` và không được dùng làm phép cấp trust. Sau khi bỏ mục tin cậy nhầm của cả `/private/tmp`, `grok inspect` một lần ở root và một lần ở `sub/` đều ghi `trusted: yes`, chỉ dẫn `Agents.md`, và cả `pss-grok-probe` lẫn `pss-grok-paths` (`paths: ["**/*.go"]`) với nguồn `project`. Một probe Ask `grok/grok-4.7` qua Paseo `0.21.3` tại root (agent `c5bc6597`, mode ask) trả token `PSS-GROK-AGENTS-OK` là PRESENT, `pss-grok-probe` AVAILABLE và `pss-grok-paths` MISSING; activity không ghi tool đọc tệp. `grok inspect` liệt kê skill có `paths:`. Ngữ cảnh Ask mà model báo thì không có skill đó. Chưa thu catalog ACP thô. Nhật ký: cùng tệp, mục Lượt 12.

## Cursor

Kết quả nghiệm thu lịch sử cho Cursor Agent.

- Project skills (official): `.agents/skills/` và `.cursor/skills/`. PSS dùng `.agents/skills/` làm canonical.
- User skills (official): `~/.cursor/skills/` và `~/.agents/skills/` — [Cursor Agent Skills](https://cursor.com/docs/context/skills). **Không** dùng `CURSOR_CONFIG_DIR/skills` làm giả thuyết phân phối (đã bác bỏ ở UAT-01).
- Native Discovery project-scope **unscoped**: UAT-01 xác minh catalog session liệt kê skill trong `.agents/skills/` **không** qua glob filesystem ([UAT-01](reports/UAT-01-readiness.md)). Tái xác nhận 2026-12-07 trên Cursor Agent `2026.12.02-8b70b6c` với probe không có `paths` ([paths discovery report](reports/cursor-project-skills-paths-discovery.md)).
- **Limitation (2026-12-07):** skill project có frontmatter `paths:` (ví dụ `**/*.go`) **không** xuất hiện trong native catalog `<agent_skills>` trên Cursor Agent CLI/ACP bản đã đo — Global user-scope và project unscoped vẫn PRESENT; inventory disk vẫn PASS. Đọc tệp khớp `paths` trong cùng phiên **không** đưa skill vào catalog. Không dùng ánh xạ `.cursor/skills` để “sửa” triệu chứng này khi nguyên nhân là `paths`. Chi tiết và checklist verify: [paths discovery report](reports/cursor-project-skills-paths-discovery.md).
- Alias PATH `cursor-agent` có thể trỏ binary khác (đã gặp Grok). Phép đo Cursor ngày 2026-12-07 dùng binary phiên bản dưới `~/.local/share/cursor-agent/versions/<ver>/cursor-agent`. Cấu hình Paseo Cursor trước chuyển đổi cũng ghim binary này.
- User-global distribution (G05): PASS — official `~/.cursor/skills/` verified ALT-3; isolated `HOME` không tách Keychain ([auth analysis](reports/UAT-01-g05-auth-analysis.md), [Step 2](reports/UAT-01-g05-alt3-step2.md)).
- Native Discovery (G06): PASS cho project skill **không** `paths` trên `.agents/skills/`. Path-scoped: xem limitation trên.
- Desktop/Interactive Picker: deferred (G10). CLI/ACP đủ cho workflow đã đo.
- Evidence Loading ACP: M6 PASS.

## Kiro

- Native CLI V3 và ACP V3: discovery/load `.agents` đã xác minh ([G21 Closure](reports/g21-closure.md)).
- **Paseo production (từ 2026-12-06):** launch `kiro-cli acp --agent-engine v3` (bỏ `--trust-tools`, V3 không nhận flag này; Paseo `auto_accept` duyệt tool). Agent Kiro mới tạo qua `paseo run` thấy `manage-project-skills` trong catalog. Trên `kiro-cli 3.8.2`, ACP V3 kết nối MCP HTTP do client cấp kèm header `Authorization` và gọi tool thành công (probe tên `flowly`), đúng kiểu Worklane inject. Phiên Kiro mới trong workspace `General` của project `vbi` (đã liên kết board Worklane) nhận MCP `flowly` do Worklane inject và gọi `worklane_list_cards` thành công (5 card), 2026-12-06. Tool `flowly_*` của phiên gắn card dùng cùng cơ chế inject nhưng chưa thử trực tiếp. Rollback: khôi phục `~/.paseo/config.json.bak-kiro-v3-20261206` rồi `paseo reload`.
- Kiểm lại L1 ngày 2026-12-06 (`kiro-cli 3.8.2`, macOS, fixture `/tmp` có skill `pss-l1-probe` dưới `.agents/skills/`, client ACP tự viết gửi `initialize` + `session/new`): `kiro-cli acp --trust-tools=` chỉ advertise `graphify`, skill probe **ABSENT**; `kiro-cli acp --agent-engine=v3` advertise 31 commands gồm `pss-l1-probe`. L1 giữ nguyên.
- Nested CWD có thể thiếu skill — mở tại **Git root**; G08 deferred.
- Symlink `.kiro/skills/<name> -> ../.agents/skills/<name>` chỉ là phương án fixture lịch sử, không phải yêu cầu kiến trúc PSS.
- Evidence: [M4 functional](reports/M4-functional-verification.md) · [G21 Closure](reports/g21-closure.md).

## Antigravity

- Đọc canonical `.agents/` đã xác minh.
- Global CLI: `.gemini/config/skills` và `.gemini/antigravity-cli/skills` (M4); runtime cũng native-discover `~/.agents/skills` trên CLI đã đo.
- Interactive Picker: deferred; dùng slash/catalog đã đo.
- Real-task skill selection qua Paseo: **Qualified PASS** — runtime load evidence PASS; independent catalog protocol capture còn hạn chế ([report](reports/antigravity-real-task-verification.md)).
- Evidence: M4 Closure / functional verification · Antigravity real-task report.

## Paseo

- Paseo là lớp điều phối tùy chọn. Workspace phải dùng được qua native runtime độc lập.
- Khi dùng Paseo, giữ daemon/home thử nghiệm tách biệt; tắt MCP không cần thiết.
- Khi đo discovery theo project, dùng `--workspace <id>` (hoặc phiên trong đúng workspace project). `paseo run --cwd …` từ phiên đã gắn workspace khác có thể giữ cwd caller và bỏ qua `--cwd` ([paths discovery report](reports/cursor-project-skills-paths-discovery.md#4-paseo-methodology-note)).
- Thiết lập provider `grok` và phép đo qua Paseo `0.21.3` ngày 2026-12-14 được ghi ở mục [Grok Build CLI](#grok-build-cli).
- R2.3 (Paseo Desktop/daemon **0.18.1**): Kiro và Antigravity đạt **PASS chức năng** trên fixture disposable với Management Skill ứng viên `7363e23` bằng path/tool loading. Tại R2.3 chưa xác minh native catalog discovery `.agents` qua Paseo; với Kiro, phần này PASS từ 2026-12-06 sau khi chuyển sang ACP V3 (mục Kiro). Antigravity có thể cần `paseo permit` cho lệnh kiểm kê chỉ đọc và dọn artifact brain mode `plan`. [R2.3](reports/R2.3-paseo-native-runtime-acceptance.md) · [Compatibility backlog](reports/compatibility-backlog.md)

## Tương thích runtime (tóm tắt v1.0.1)

| Provider | Đánh giá theo Management Skill | Native discovery catalog |
| --- | --- | --- |
| Codex | PASS (R2.2) | Đã xác minh trong phạm vi trước đó |
| Cursor | PASS (R2.2) | Project unscoped `.agents/skills/` đã xác minh; skill có `paths:` không vào `<agent_skills>` trên CLI/ACP đã đo (2026-12-07) |
| Kiro native | Đã xác minh CLI/ACP V3 trước R2 | Qua Paseo production: PASS từ 2026-12-06 (ACP V3) |
| Antigravity | PASS chức năng qua Paseo (R2.3) | Catalog protocol độc lập vẫn hạn chế |

Không tuyên bố “full native discovery trên tất cả provider”.

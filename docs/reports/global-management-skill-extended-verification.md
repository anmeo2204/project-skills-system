# Extended Global Management Skill Verification — Kiro & Antigravity

**Kết luận** — **CONDITIONAL GO** cho UAT-03.  
Native shared path `~/.agents/skills/manage-project-skills/` **PASS** trên Kiro CLI và Antigravity CLI. Codex/Cursor giữ kết quả PASS từ [installation report](global-management-skill-installation.md). Paseo còn **PARTIAL** (diagnostic Ready; lượt skill qua daemon cô lập bị chặn cổng production).  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `3b4e536`  
**Đích duy nhất** — `<HOME>/.agents/skills/manage-project-skills/`  
**Không** tạo copy/symlink/adapter provider-specific. Không đổi global config, credentials hay golang-core. Không chạy lại Codex/Cursor.  
**Điểm dừng** — Trước UAT-03 để người dùng review.

Evidence: [`v1.0.2:docs/reports/evidence/global-mgmt-skill-extended/`](https://github.com/anmeo2204/project-skills-system/tree/v1.0.2/docs/reports/evidence/global-mgmt-skill-extended/) · Prior: [`v1.0.2:docs/reports/evidence/global-mgmt-skill/`](https://github.com/anmeo2204/project-skills-system/tree/v1.0.2/docs/reports/evidence/global-mgmt-skill/)

## 1. Runtime versions và binary

| Agent | Binary đã xác minh | Version |
| --- | --- | --- |
| Kiro CLI | `<HOME>/.local/bin/kiro-cli` | `3.8.2` |
| Antigravity CLI | `<HOME>/.local/bin/agy` | CLI `--version` `1.5.22`; Paseo diagnostic báo `1.5.24` |
| Paseo Desktop CLI | `/Applications/Paseo.app/Contents/Resources/bin/paseo` | `0.18.1` |
| Codex (giữ) | `<HOME>/.local/bin/codex` | `0.173.0` |
| Cursor (giữ) | `<HOME>/.local/share/cursor-agent/versions/2026.12.02-8b70b6c/cursor-agent` | `2026.12.02-8b70b6c` |

Auth: `kiro-cli whoami` đã đăng nhập (IDC). Antigravity chạy được model turn (không đọc credential). Không logout/login.

Fixture: `<TMP_FIXTURE>` với `project-a` / `project-b` (workspace initialized, không có `manage-project-skills` project-scope).

## 2. Capability matrix — bốn Agent

| Chiều | Codex | Cursor | Kiro 3.8.2 | Antigravity CLI |
| --- | --- | --- | --- | --- |
| User-scope discovery tại `~/.agents/skills` | **PASS** | **PASS** | **PASS** — catalog `origin: user`, đúng 1 mục | **PASS** — catalog nhóm User `.agents/skills`, đúng path canonical |
| Exact canonical `SKILL.md` | **PASS** | **PASS** | **PASS** — `Loaded skill` → `<HOME>/.agents/skills/manage-project-skills/SKILL.md` | **PASS** — `read_file` đúng path, 1994 bytes |
| Skill selection | **PASS** | **PASS** | **PASS** — `/manage-project-skills` + `disclose_context` | **PASS** — chọn và đọc skill |
| Read-only inventory | **PASS** | **PASS** | **PASS** — local skills = 0 | **PASS** — local skills = 0 |
| Cross-project reuse | **PASS** | **PASS** | **PASS** — project-b | **PASS** — project-b |
| Không duplicate entry | **PASS** | **PASS** | **PASS** — 1 catalog entry | **PASS** — 1 trong nhóm `.agents/skills` |
| Progressive loading | **PASS** (không đọc reference khi inventory) | **PASS** | **PASS** — metadata `progressivelyLoaded: true` / tokens 0 trước load; sau `disclose_context` nạp thân; 0 đọc `discovery-review.md` | **PASS** — catalog không cần tool; load chỉ `SKILL.md`; 0 đọc reference |
| Native vs explicit file read | Structured / shell cat | Native catalog + `readToolCall` | Native catalog + `disclose_context` (không phải copy path tay) | Native catalog (0 tool) + `read_file` khi load |
| Paseo | Trước đây PASS (M4) | Trước đây PASS (M4 ACP) | **PARTIAL** — diagnostic Ready; daemon cô lập `EADDRINUSE :6767` | **PARTIAL** — diagnostic Ready; cùng giới hạn daemon |
| Provider copy/symlink | Không | Không | Không | Không |

Tài liệu Antigravity vẫn nêu global chính thức dưới `~/.gemini/config/skills` (và CLI-only `.gemini/antigravity-cli/skills`). **Đo thực tế CLI 1.5.22** đã native-discover `~/.agents/skills` — đủ cho shared install, không cần compatibility copy trong phạm vi này.

## 3. Kiro — evidence tóm tắt

| Ca | Kết quả | Evidence |
| --- | --- | --- |
| Catalog | **PASS** — `available_commands_update` có `manage-project-skills`, `origin: user`, count=1; context URI `file://<HOME>/.agents/skills/manage-project-skills/SKILL.md` | `kiro-v1-catalog-a.stream.jsonl` |
| Load | **PASS** — `Loaded skill: manage-project-skills`, id path canonical; cần `--trust-tools` gồm `disclose_context` (session, không sửa global config) | `kiro-v2b-load-a.stream.jsonl` |
| Inventory | **PASS** — load + `ls .agents/skills/` → 0 skill local | `kiro-v3d-exec-a.stream.jsonl` |
| Reuse | **PASS** — project-b load cùng path, không bản local | `kiro-v4b-reuse-b.stream.jsonl` |

Phân biệt: discovery là catalog/metadata native; body load qua `disclose_context` / `load_resource`. Không dùng symlink `.kiro/skills` (khác M4 mapping thử nghiệm).

## 4. Antigravity — evidence tóm tắt

| Ca | Kết quả | Evidence |
| --- | --- | --- |
| Catalog | **PASS** — 0 tool; marker `USER_SCOPE_MANAGE_PROJECT_SKILLS`; path canonical | `agy-v1-catalog-a.stream.jsonl` |
| Load | **PASS** — `read_file` canonical; session allow-rule `read_file(<path>)` (không sửa `~/.gemini` settings) | `agy-v2c-load-a.stream.jsonl` |
| Inventory / Reuse | **PASS** — load + `ls .agents/skills/` empty trên a/b; headless cần `--dangerously-skip-permissions` kèm `--sandbox` cho shell inventory (không tắt sandbox) | `agy-v3e-exec-a.stream.jsonl`, `agy-v4e-reuse-b.stream.jsonl` |

Side effect: một lượt `--mode plan` đã ghi `~/.gemini/antigravity-cli/brain/.../implementation_plan.md`. Đã gỡ đúng file đó sau khi xác nhận nội dung thuộc phép thử. Không tạo skill copy.

## 5. Paseo — giới hạn và đề xuất

| Mục | Kết quả |
| --- | --- |
| `paseo provider diagnostic kiro` | Ready — binary `<HOME>/.local/bin/kiro-cli` 3.8.2, ACP initialize/session ok |
| `paseo provider diagnostic antigravity` | Ready — binary `<HOME>/.local/bin/agy`, version diagnostic 1.5.24 |
| Daemon cô lập `--home <fixture>` | **BLOCKED** — `listen EADDRINUSE 127.0.0.1:6767` (trùng daemon production). Không dừng daemon production, không đổi config production. |
| Lượt skill đầy đủ qua Paseo | **Not verified** trong lượt này |

**Đề xuất (không tự triển khai):**

1. Direct native session (đã đủ cho shared-path native) — ưu tiên cho UAT-03 nếu chỉ cần Codex/Cursor/Kiro/Antigravity CLI.  
2. Paseo follow-up: daemon test với port/`--home` không đụng 6767, tắt MCP inject không cần thiết, rồi lặp catalog/load/inventory — hoặc phiên trực tiếp do người dùng trên fixture.  
3. Không cần provider-specific copy cho Kiro/Antigravity dựa trên evidence native hiện có.  
4. Antigravity headless: giữ session allow-rule / skip-permissions có kiểm soát; tránh `--mode plan` nếu không muốn artifact brain.

## 6. Preservation

| Kiểm tra | Kết quả |
| --- | --- |
| Checksum hai file đích | Khớp pin `18aaeed` |
| Không có copy `manage-project-skills` tại `.kiro`, `.gemini/config`, `.gemini/antigravity-cli`, `.cursor`, `.codex`, golang-core | Absent |
| golang-core HEAD | `938dcab` không đổi; có untracked docs ngoài phạm vi lượt này (không do PSS tạo) |
| Global Management Skill | Giữ nguyên |

Chi tiết: `v1.0.2:docs/reports/evidence/global-mgmt-skill-extended/preservation-extended.json`.

## 7. Quyết định UAT-03

| Điều kiện | Trạng thái |
| --- | --- |
| Shared install còn hiệu lực | PASS |
| Codex + Cursor shared path | PASS (baseline) |
| Kiro shared path native | PASS |
| Antigravity shared path native | PASS |
| Paseo end-to-end skill turn | PARTIAL |

**CONDITIONAL GO** — đủ để người dùng duyệt mở UAT-03 trên CLI native (Codex/Cursor/Kiro/Antigravity) với bản shared duy nhất. Điều kiện còn mở: Paseo skill-turn cô lập nếu pilot yêu cầu đường Paseo trước UAT-03.

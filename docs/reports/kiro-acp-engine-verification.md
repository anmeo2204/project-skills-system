# G21 — Kiro ACP Engine Verification

**Kết luận** — **CONDITIONAL GO** cho remediation Paseo (chưa áp dụng).  
**Root cause** — **CONFIRMED**: `kiro-cli acp` mặc định **không** dùng engine v3 và chỉ advertise skill từ `~/.kiro/skills`. `kiro-cli acp --agent-engine=v3` **khôi phục** Discovery `~/.agents/skills` + project `.agents/skills`, ngang `kiro-cli chat --agent-engine v3`.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `d4ddb3f` → commit lượt này  
**Pilot** — golang-core `b173526` · CWD Git root  
**Binary** — `kiro-cli 3.8.2` · Paseo Desktop `0.18.1` (đối chiếu config, không đổi)  
**Phạm vi** — Read-only runtime. Không sửa production Paseo config, Skills, golang-core, credentials. Không dừng daemon.

Evidence: [`v1.0.2:docs/reports/evidence/g21-kiro-acp-engine/`](https://github.com/anmeo2204/project-skills-system/tree/v1.0.2/docs/reports/evidence/g21-kiro-acp-engine/) · Prior: [Investigation](kiro-runtime-discovery-investigation.md)

## 1. Flag support (trước khi chạy)

| Invocation | CLI support | Ghi chú |
| --- | --- | --- |
| `kiro-cli chat --agent-engine v3` | **Supported** | `chat.agentEngine=v3` (global) |
| `kiro-cli acp` (default) | **Supported** | `acp.agentEngine` **unset** |
| `kiro-cli acp --agent-engine=v3` | **Supported** | |
| `kiro-cli acp --agent-engine=v3 --trust-tools=…` | **Rejected** | Exit 2: `arguments are not supported with --agent-engine=v3: --trust-tools` — evidence `C-acp-v3-trust-tools-rejected.*`, `C-v3-with-trust-tools.stderr.txt` |

Không đổi thí nghiệm im lặng: lần C đầu dùng `--trust-tools=` đã fail và được giữ làm evidence; C chính thức chạy **không** `--trust-tools`.

## 2. A/B/C comparison matrix

| Chiều | A · `chat --agent-engine v3` | B · `acp` default | C · `acp --agent-engine=v3` |
| --- | --- | --- | --- |
| Launch args đã chạy | `kiro-cli chat --agent-engine v3 --no-interactive --trust-workspace --output-format stream-json --trust-tools=` (+ load case với `disclose_context,load_resource`) | `kiro-cli acp --trust-tools=` | `kiro-cli acp --agent-engine=v3` |
| Engine quan sát | v3 (chat) | **Không v3** — vendor `_kiro.dev/commands/available`; modes `kiro_default` / `kiro_planner` / `kiro_guide` | v3 — `sessionId` dạng `sess_…`; `available_commands_update` |
| Global `~/.agents/skills` Discovery | **PASS** — `manage-project-skills` origin `user` | **FAIL** — không có trong `prompts` | **PASS** — `manage-project-skills` origin `user` |
| Project `.agents/skills` Discovery | **PASS** — `golang-security` origin `workspace` | **FAIL** | **PASS** — `golang-security` origin `workspace` |
| Catalog size (skill) | 31 (incl. cả hai) | **2** (`graphify`, `orca-computer-use`) | 31 skill commands (+ `general-task-execution`) |
| Selection / Loading | **PASS** load native → `<HOME>/.agents/skills/manage-project-skills` | Catalog-only confirm ABSENT; load body **không** áp dụng (skill vắng) | Catalog PRESENT; body load qua ACP **NOT VERIFIED** (không `--trust-tools` trên v3; không auto-approve production) |
| ACP notifications | n/a (chat stream-json) | `_kiro.dev/commands/available` (`prompts: 2`); `_kiro.dev/metadata`; `_kiro.dev/subagent/list_update` | `session/update` / `available_commands_update`; `_kiro/*` V3 extensions — **không** dùng `_kiro.dev/commands/available` |
| Khớp Paseo production? | Không (Paseo dùng `acp`) | **Có** — Paseo command = `kiro-cli acp --trust-tools @flowly/…` **không** `--agent-engine` | Chưa — cần đổi launch (và bỏ `--trust-tools`) |

### Evidence files

| Case | Files |
| --- | --- |
| A catalog | `A-chat-v3.stream.jsonl` |
| A load | `A-chat-v3-load.stream.jsonl` |
| B | `B-acp-default.raw.json`, `B-acp-default.summary.json` |
| C reject trust-tools | `C-acp-v3-trust-tools-rejected.*`, `C-v3-with-trust-tools.stderr.txt` |
| C success | `C-acp-v3.raw.json`, `C-acp-v3.summary.json` |
| Matrix | `matrix-summary.json` |

## 3. Direct ACP vs Paseo integration

| Điểm | Direct ACP (lượt này) | Paseo 0.18.1 production (đọc config/log trước đó) |
| --- | --- | --- |
| Command | B: `acp`; C: `acp --agent-engine=v3` | `kiro-cli acp --trust-tools @flowly/…` — **giống B**, không giống C |
| Skill advertise | B: 2 prompts `.kiro`; C: full `.agents` via `available_commands_update` | Daemon từng nhận `_kiro.dev/commands/available` với `prompts: [2]` rồi **Method not found** |
| Composer slash | Client probe đọc notify/update trực tiếp | Vendor `_kiro.dev/*` bị drop trên daemon; V3 `available_commands_update` là đường Paseo đã hỗ trợ cho ACP khác |
| Flowly `--trust-tools` | Tương thích B; **cấm** trên C/v3 | Hiện gắn trên command production → **chặn** chuyển thẳng sang v3 nếu giữ nguyên flag |

## 4. Root cause — confirmed vs hypothesis

| Khẳng định | Trạng thái |
| --- | --- |
| Default `kiro-cli acp` chỉ catalog `~/.kiro/skills` (2 skill trên máy này) | **CONFIRMED** (B) |
| `acp --agent-engine=v3` restore `~/.agents` + project `.agents` | **CONFIRMED** (C) |
| `chat --agent-engine v3` đã đủ Discovery + Loading shared path | **CONFIRMED** (A) |
| Paseo production đang ở hành vi B vì thiếu `--agent-engine v3` | **CONFIRMED** (config đọc được; không sửa) |
| `--trust-tools` không dùng được với ACP v3 3.8.2 | **CONFIRMED** |
| `acp.agentEngine` unset ⇒ default ≠ v3 dù `chat.agentEngine=v3` | **CONFIRMED** (settings + hành vi B) |
| Cơ chế thay thế trust Flowly MCP trên ACP v3 | **NOT VERIFIED** |
| Body load / progressive load qua ACP v3 client | **NOT VERIFIED** trong lượt này |

## 5. G21 disposition

| Trước | Sau verification |
| --- | --- |
| G21 NOT VERIFIED / PARTIAL | **Root cause CONFIRMED** · Discovery trên ACP **default FAIL** · ACP **v3 PASS** (catalog) |
| Paseo Kiro `.agents` parity | Vẫn **NO-GO** trên production hiện tại; **CONDITIONAL GO** nếu áp dụng remediation tối thiểu rồi đo lại |

## 6. Minimal recommended remediation (không áp dụng)

Smallest Paseo launch change **đề xuất** (chờ duyệt riêng):

```json
"command": ["kiro-cli", "acp", "--agent-engine", "v3"]
```

Đồng thời **gỡ** `--trust-tools @flowly/…` khỏi command ACP v3 (CLI từ chối kết hợp). Hậu quả Flowly MCP pre-trust trên Kiro-via-Paseo: **NOT VERIFIED** — cần phương án V3 riêng hoặc chấp nhận approval từng tool.

**Không** tạo symlink/copy skill sang `.kiro`.  
Fallback an toàn ngay: skill-critical UAT dùng **`kiro-cli chat --agent-engine v3`** (Case A đã PASS).

## 7. Quyết định

**CONDITIONAL GO** — đủ bằng chứng để:

1. Giữ canonical PSS tại `.agents` / `~/.agents`.  
2. Phân loại G21: ACP default = limitation đã đo; ACP v3 = path khôi phục Discovery.  
3. Đề xuất (chưa làm) đổi Paseo Kiro launch sang `--agent-engine v3` và tách Flowly trust.  
4. Không mở giả định parity Paseo cho đến khi config được duyệt và verify lại trên golang-core.

**Không** phát hành v1.0.0. **Không** sửa golang-core.

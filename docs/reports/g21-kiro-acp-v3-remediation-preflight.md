# G21.1 — Kiro ACP V3 Remediation Preflight

**Kết luận** — **CONDITIONAL GO** cho migration production (chưa áp dụng).  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `2dcd279`  
**Binary** — `kiro-cli 3.8.2` · Paseo Desktop `0.18.1`  
**Phạm vi** — Read-only / isolated ACP. Không đổi production config, không restart daemon, không sửa Flowly/PSS Core/golang-core, không skill copy/symlink.

Evidence: [`v1.0.2:docs/reports/evidence/g21-1-kiro-acp-v3-preflight/`](https://github.com/anmeo2204/project-skills-system/tree/v1.0.2/docs/reports/evidence/g21-1-kiro-acp-v3-preflight/) · Prior: [G21 Verification](kiro-acp-engine-verification.md)

## 1. Current Paseo Kiro launch

Sanitized snapshot: `paseo-kiro-config.sanitized.json`

```json
"command": [
  "kiro-cli", "acp",
  "--trust-tools",
  "@flowly/flowly_add_artifact,@flowly/flowly_get_task,...(16 Flowly tools)"
],
"options": { "auto_accept": true }
```

| Fact | Evidence |
| --- | --- |
| `extends: "acp"` | config |
| `--trust-tools` lists only `@flowly/…` tool IDs | config |
| `~/.kiro/settings/mcp.json` → `mcpServers: {}` | filesystem |
| Flowly **không** đăng ký trong Kiro MCP file | empty servers |
| Flowly tới agent qua **Paseo MCP injection** vào ACP `session/new` | [Paseo custom-providers / plugin hooks docs](https://github.com/getpaseo/paseo/blob/main/docs/custom-providers.md); daemon có client `flowly-session-reads` |
| `permissions.yaml` đã có `capability: mcp` / `match: ["flowly/*"]` / `effect: allow` | metadata-only inspect |
| `auto_accept: true` | Paseo auto-approves ACP `session/request_permission` khi có allow option |

### Vì sao `--trust-tools` đang “cần”

1. **V2 consent shortcut** — pre-approve Flowly MCP tools trên harness V2 khi Paseo inject MCP.  
2. **Side effect quan trọng (official)** — launch có `--trust-tools` khiến `kiro-cli acp` **ở lại V2**, kể cả khi máy có thể chạy V3 (`acp.agentEngine` unset). Đó là lý do production khớp G21 Case B (catalog chỉ `~/.kiro/skills`).  
3. Trên **ACP V3**, flag bị **reject** (G21 + docs migration).

## 2. Official V3 permission / approval

Nguồn: [Agent harness — ACP clients](https://kiro.dev/docs/cli/agent-harness/), [ACP V3 migration](https://kiro.dev/docs/cli/v3/acp-migration/), [Permissions migration](https://kiro.dev/docs/cli/v3/permissions/) · copy cục bộ `official-docs-notes.md`

| Cơ chế V2 launch | Thay thế V3 |
| --- | --- |
| `--trust-tools` / `--trust-all-tools` trên `acp` | **Cấm** với `--agent-engine=v3` |
| Pre-trust tool names | `session/request_permission` + client chọn `allow_once` / `allow_always` (+ `_meta.kiro.consent`) |
| Persistent allow | `~/.kiro/settings/permissions.yaml` capability rules (đã có `mcp`/`flowly/*`) |
| Paseo UX | `options.auto_accept: true` (đã bật) — tương đương client auto-select allow khi agent cung cấp option |

Minimal supported V3 launch (Kiro):

```text
kiro-cli acp --agent-engine=v3
```

Không kèm `--trust-tools`, `--agent`, `--model`, `--effort`.

## 3. Isolated verification results

### 3.1 Skill selection + loading (ACP V3) — **PASS**

Probe: `acp-v3-skill-load.*` · CWD golang-core · `mcpServers: []` · client auto-allow `session/request_permission`

| Skill | Catalog | Permission | Loaded path |
| --- | --- | --- | --- |
| `manage-project-skills` | PRESENT | `Load skill: manage-project-skills` → `accept` (capability `skill`) | `<HOME>/.agents/skills/manage-project-skills` |
| `golang-security` | PRESENT | `Load skill: golang-security` → `accept` | `<PILOT_REPO>/.agents/skills/golang-security` |

`_kiro/mcp/status` trong probe: `servers: []` (đúng vì không inject Flowly).

### 3.2 Flowly MCP under V3 — **BLOCKED (isolated)**

Xem `flowly-isolated-blocker.md`. Không thể chứng minh discovery/invocation Flowly trên ACP V3 mà không:

- mở session Paseo production với command V3, hoặc  
- daemon Paseo cô lập (port `6767` đang bị production giữ — không được stop).

**Hypothesis (chưa xác minh end-to-end):** sau khi bỏ `--trust-tools` và chạy V3, Flowly vẫn được Paseo inject qua `mcpServers`; consent dựa vào `permissions.yaml` `flowly/*` allow và/hoặc `auto_accept`.

### 3.3 Paseo session / model / existing sessions — assessment

| Mục | Đánh giá |
| --- | --- |
| Session create | V3 dùng `session/new` + modes/config options (G21 Case C đã tạo `sess_…`) |
| Model selection | V3: `session/set_config_option` / UI Paseo — **không** `--model` trên launch |
| Permission requests | V3: `session/request_permission`; Paseo `auto_accept` đã hỗ trợ (daemon từng log Auto-accepting ACP permission) |
| Existing V2 Kiro sessions | Có thể không tương thích in-place; **kỳ vọng mở session mới** sau đổi command |
| Composer slash | V3 dùng `available_commands_update` (Paseo đã có đường chuẩn); tránh phụ thuộc `_kiro.dev/commands/available` (V2; daemon từng Method not found) |

## 4. Flowly compatibility matrix

| Capability | V2 + `--trust-tools` (production hiện tại) | ACP V3 proposed | Isolated result |
| --- | --- | --- | --- |
| Skill `.agents` discovery | FAIL | PASS | PASS (G21 C + G21.1) |
| Skill native load | N/A (vắng catalog) | PASS với permission | **PASS** |
| Flowly MCP inject by Paseo | Assumed working | Assumed unchanged | **NOT VERIFIED** |
| Flowly tool pre-trust via `--trust-tools` | Yes (forces V2) | **Impossible** | Reject confirmed |
| Flowly allow via `permissions.yaml` | Present | Present | Rule exists; **runtime NOT VERIFIED** |
| Flowly allow via Paseo `auto_accept` | Secondary | Primary fallback | Mechanism exists; **Flowly call NOT VERIFIED** |

## 5. Exact proposed configuration diff (không áp dụng)

**File:** `~/.paseo/config.json` → `agents.providers.kiro`

```diff
 "command": [
   "kiro-cli",
   "acp",
-  "--trust-tools",
-  "@flowly/flowly_add_artifact,@flowly/flowly_get_task,@flowly/flowly_propose_idea,@flowly/flowly_read_external,@flowly/flowly_read_ticket,@flowly/flowly_recall,@flowly/flowly_remember,@flowly/flowly_remove_artifact,@flowly/flowly_remove_idea,@flowly/flowly_report_progress,@flowly/flowly_search,@flowly/flowly_set_tags,@flowly/flowly_set_type,@flowly/flowly_suggest_next_moves,@flowly/flowly_update_idea,@flowly/flowly_update_status,@flowly/flowly_update_workpad"
+  "--agent-engine",
+  "v3"
 ],
 "options": {
   "auto_accept": true
 }
```

**Không** đề xuất trong lượt này: đổi `permissions.yaml`, Flowly source, PSS Core, skill topology, golang-core.

Optional (ngoài diff tối thiểu, không bắt buộc): `kiro-cli settings acp.agentEngine v3` — flag trên command đã đủ và rõ ràng hơn cho Paseo.

## 6. Security implications

| Chủ đề | Ảnh hưởng |
| --- | --- |
| Gỡ `--trust-tools` | Mất pre-trust V2; chuyển sang policy V3 + ACP permission UX |
| `permissions.yaml` `mcp`/`flowly/*` allow | Đã tồn tại — Flowly MCP calls có thể **không** hỏi lại nếu policy match (kiểm tra sau migrate) |
| `auto_accept: true` | Đã bật — không thêm global auto-approval mới trong plan này |
| Không đề xuất `--trust-all-tools` / bypass | Tuân thủ constraint |
| Skill load prompts | V3 yêu cầu consent `capability: skill` — Paseo auto_accept sẽ trả lời nếu bật |
| Auth / Keychain | Không đụng |

## 7. Verification checklist (sau khi được phép đổi config)

1. Backup `~/.paseo/config.json` (copy cạnh file).  
2. Áp dụng diff tối thiểu; **không** restart daemon trừ khi Paseo yêu cầu reload config (ưu tiên reload provider / session mới).  
3. Session Kiro **mới** trên golang-core: catalog có `manage-project-skills` + `golang-security`.  
4. Load native hai skill (đường canonical).  
5. Xác nhận Flowly tools xuất hiện (`_kiro/mcp/status` hoặc tool list) và một call đọc-only (`flowly_get_task` hoặc tương đương) trên card thử **không production-critical**.  
6. Xác nhận permission UX: không kẹt; `auto_accept` hoặc yaml allow hoạt động.  
7. Composer `/` thấy skills (available_commands_update).  
8. Ghi PASS/FAIL vào follow-up report; cập nhật G21.

## 8. Rollback procedure

1. Khôi phục `command` cũ (có `--trust-tools` Flowly list) từ backup.  
2. Mở **session Kiro mới** (session V3 cũ có thể bỏ).  
3. Xác nhận lại Flowly tools pre-trust trên V2 path.  
4. Chấp nhận tạm thời mất `.agents` Discovery trên Paseo Kiro (trạng thái G21 Case B).  
5. Fallback skill-critical: `kiro-cli chat --agent-engine v3`.

## 9. Outstanding release gaps (không reopen UAT đã đóng)

| Gap | Ghi chú |
| --- | --- |
| Evidence sanitization | Evidence mới đã redact email/token patterns; raw streams có thể còn path user home — chấp nhận trong pilot private repo |
| Stale UAT state docs | Một số báo cáo M4/UAT-00 vẫn mô tả Cursor/Kiro gaps lịch sử; không sửa lại milestone đã GO — chỉ trỏ G21/G21.1 |
| Flowly@ACP-V3 E2E | Outstanding đến khi migrate + checklist |
| Isolated Paseo daemon | Vẫn blocked bởi `:6767` |

## 10. Quyết định

**CONDITIONAL GO** — đủ điều kiện đề xuất migrate khi người dùng chấp nhận:

1. Skill Discovery/Loading ACP V3 đã PASS cô lập.  
2. Flowly E2E trên V3 **chưa** đo — phải nằm trong cửa sổ verify ngay sau đổi config (hoặc chấp nhận rủi ro tạm thời + rollback sẵn).  
3. Diff tối thiểu: thay `--trust-tools …` bằng `--agent-engine v3`; giữ `auto_accept`.  
4. Không áp dụng trong lượt preflight này.

**NO-GO** nếu yêu cầu “Flowly đã chứng minh trên V3 trước mọi thay đổi config” mà không cho phép một lần verify production/session mới hoặc daemon cô lập.

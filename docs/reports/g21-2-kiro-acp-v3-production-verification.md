# G21.2 — Controlled Kiro ACP V3 Production Migration Verification

**Kết luận** — **NO-GO** giữ V3 trên production. Migration đã thử, **Flowly MCP FAIL**, **đã rollback** về cấu hình baseline.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `729754d`  
**Binary** — `kiro-cli 3.8.2` · Paseo Desktop CLI `0.18.1`  
**Pilot cwd** — `/Volumes/Work/alvenix/projects/golang-core`

Evidence: [`docs/reports/evidence/g21-2-kiro-acp-v3-prod/`](evidence/g21-2-kiro-acp-v3-prod/)  
Prior: [G21](kiro-acp-engine-verification.md) · [G21.1](g21-kiro-acp-v3-remediation-preflight.md)

## 1. Phase 1 — Preflight

| Check | Result |
| --- | --- |
| Versions | Kiro CLI 3.8.2; Paseo app CLI 0.18.1 (PATH `paseo` 0.12.0 không dùng cho daemon) |
| Active Kiro on golang-core | Chỉ idle/closed; không turn đang chạy |
| Flowly active golang cards | 0 |
| Config matches G21.1 baseline | **Yes** — `kiro-cli acp --trust-tools @flowly/…` · `auto_accept: true` |
| Backup | SHA-256 `e4165230dea438fa26f3a65a09d1e3286356773e3a1e0a86dbcc54b1cf8986e8` (sanitized public record in evidence) |
| Disruption stop | Không cần dừng |

## 2. Phase 2 — Migration (temporary)

**Diff đã áp dụng rồi rollback:**

```diff
 "command": [
   "kiro-cli",
   "acp",
-  "--trust-tools",
-  "@flowly/…"
+  "--agent-engine",
+  "v3"
 ]
```

| Step | Result |
| --- | --- |
| Write `~/.paseo/config.json` | Post SHA `457932b1…` |
| `paseo reload` (không daemon restart) | `appliedPaths: ["agents.providers"]` |
| Preserved | `options.auto_accept`, MCP files, `permissions.yaml`, credentials, other providers |

**Lưu ý:** Session tạo **trước** `reload` vẫn spawn `--trust-tools` (process evidence). Sau `reload`, session mới spawn `--agent-engine v3`.

## 3. Phase 3 — Runtime verification matrix

| # | Criterion | Result | Structured evidence |
| --- | --- | --- | --- |
| 1 | Actual ACP V3 launch | **PASS** (transient) | `ps`: `kiro-cli acp --agent-engine v3`; inspect `Mode: vibe` + V3 mode list |
| 2 | Session create / model | **PASS** | `paseo run` completed; `Model: auto`; modes vibe/spec/… |
| 3 | Global Skill Discovery | **PASS** | Catalog lists `manage-project-skills` |
| 4 | Project Skill Discovery | **PASS** | Catalog lists `golang-security` |
| 5 | Native load `manage-project-skills` | **PASS** | Logs: Loaded skill → `/Users/[redacted]/.agents/skills/manage-project-skills` |
| 6 | Native load `golang-security` | **PASS** | Logs: Loaded skill → `…/golang-core/.agents/skills/golang-security` |
| 7 | Progressive Loading | **PASS** (observed) | Catalog metadata trước; body qua load / permission — không đọc reference trừ khi load |
| 8 | Flowly MCP injection / discovery | **FAIL** | Agent report + logs: **no** `flowly_*` tools; only core/ACP tools |
| 9 | Read-only Flowly invocation | **FAIL / not executed** | Không có tool để gọi; không có safe card bắt buộc |
| 10 | Permission behavior | **PASS** (skills) | Load skill permissions handled; không mở rộng authorization mới |
| 11 | Composer skill visibility | **PARTIAL** | Native catalog có skills trên V3; Paseo slash menu không đo UI riêng — dựa catalog/session |
| 12 | Other providers preserved | **PASS** | Diff chỉ `agents.providers.kiro.command`; cursor/grok commands unchanged in meta |

Agents (IDs redacted in evidence files): catalog golang-core, skill load, Flowly probe.

## 4. Flowly results

- V3 window: **Flowly tools absent** from session tool surface.  
- `paseo reload` báo `restartRequiredPaths` liên quan `plugins.flowly.*` (có thể stale/pending) — **không** restart daemon (không có approval).  
- Không chứng minh được Flowly hoạt động dưới Kiro ACP V3 trên production trong lượt này.

## 5. Phase 4 — Kiro real task

**SKIPPED** — runtime verification không đạt tiêu chí Flowly; rollback ưu tiên trước task security review.

## 6. Rollback

| Step | Result |
| --- | --- |
| Restore config bytes to pre SHA | **PASS** |
| `paseo reload` | **PASS** |
| Fresh Kiro session launch | `kiro-cli acp --trust-tools @flowly/…` |
| Mode | `kiro_default` (V2-style) |
| Catalog | `graphify`, `orca-computer-use` only; `manage-project-skills` **ABSENT**; `golang-security` **ABSENT** |

Production hiện tại = **baseline G21.1 / Case B** trở lại. Daemon restart **không** dùng.

## 7. Documentation corrections (release gaps)

| ID | Disposition |
| --- | --- |
| G22 stale UAT state wording | **REQUIRED BEFORE RELEASE** |
| G23 evidence sanitization | **REQUIRED BEFORE RELEASE** — evidence lượt này đã sanitize path user, email, UUID/session ids trước commit; public repo |

Không reopen milestone đã GO. Không rewrite git history.

## 8. Quyết định

**NO-GO** cho việc giữ Kiro ACP V3 trên production Paseo cho đến khi Flowly MCP injection/discovery được sửa và xác minh.

Trong cửa sổ V3 ngắn: Discovery + Loading `.agents` **đã PASS** — xác nhận lại G21/G21.1.  
Giá trị còn lại: cần follow-up Flowly+V3 (có thể cần daemon restart / plugin reload — **chưa được phép**).

**Không** phát hành v1.0.0.

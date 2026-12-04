# G21 Closure — Kiro ACP / Paseo Discovery Investigation

**Kết luận** — Đóng G21 trong phạm vi PSS. Production Paseo **giữ cấu hình đã rollback** (Kiro ACP V2 + `--trust-tools`). Flowly MCP trên Kiro ACP V3 **hoãn** sang task tích hợp Paseo Ecosystem riêng.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `b68ced3`  
**Binary** — `kiro-cli 3.8.2` · Paseo Desktop CLI `0.18.1`

Prior: [Investigation](kiro-runtime-discovery-investigation.md) · [G21 Verification](kiro-acp-engine-verification.md) · [G21.1 Preflight](g21-kiro-acp-v3-remediation-preflight.md) · [G21.2 Production Verification](g21-2-kiro-acp-v3-production-verification.md)

## 1. Quyết định đóng

| Quyết định | Trạng thái |
| --- | --- |
| Đóng điều tra G21 trong PSS | **CLOSED** |
| Giữ production launch đã rollback | **CONFIRMED** — `kiro-cli acp --trust-tools @flowly/…` · config SHA-256 `e4165230…` |
| Flowly MCP ↔ Kiro ACP V3 | **DEFERRED** — task Paseo Ecosystem riêng |
| Claim “Flowly incompatible with V3” | **NOT MADE** — root cause thiếu MCP tools **chưa xác minh** |
| Limitation “user-accepted” | **NOT CLASSIFIED** — cần phê duyệt tường minh nếu sau này chấp nhận |

Không đổi production config trong lượt closure. Không daemon restart. Không reopen milestone đã GO. Không v1.0.0.

## 2. Verified support matrix

| Surface | Status | Evidence basis |
| --- | --- | --- |
| Kiro CLI Native V3 (`kiro-cli chat --agent-engine v3`) | **Supported** | G21 Case A — global + project `.agents` catalog/load |
| Kiro ACP V3 (`kiro-cli acp --agent-engine=v3`) | **Native discovery and loading verified** | G21 Case C catalog; G21.1 / G21.2 load of `manage-project-skills` + `golang-security` |
| Kiro ACP V3 through Paseo | **Qualified support** | G21.2 transient window: skills PASS after `paseo reload`; Flowly MCP discovery **not retained** on production; rolled back |
| Kiro ACP V2 through Paseo (current production) | **Known shared-path discovery limitation** | Case B / post-rollback: catalog `graphify` / `orca-computer-use` only; `.agents` skills ABSENT |
| Flowly integration under ACP V3 | **Deferred** | Observed absence of `flowly_*` tools in G21.2 V3 window; **cause unverified** — do not treat as incompatibility proof |
| Kiro autonomous real-task skill selection through Paseo | **Not verified** | G21.2 Phase 4 SKIPPED after Flowly FAIL / rollback |

## 3. Pending items carried out of G21

| Item | Notes |
| --- | --- |
| `restartRequiredPaths` after provider reload | G21.2 `paseo reload` reported pending `plugins.flowly.enabled`, `plugins.flowly.path`, `plugins.flowly.source` — **daemon restart not approved**, left pending |
| Post-rollback Flowly invocation verification | **Missing** — rollback restored Case B skill catalog; read-only Flowly tool call on a safe card was **not** re-verified after restore |
| Flowly@ACP-V3 root-cause | Unverified — may involve injection path, plugin reload, trust-tools coupling, or other factors |
| Kiro real-task autonomy via Paseo | Still open outside closed G21 investigation |

## 4. Related pilot note (outside Kiro)

Antigravity real-task verification on golang-core was run in the same closure package: [antigravity-real-task-verification.md](antigravity-real-task-verification.md). That result does **not** close the Kiro autonomy gap above.

## 5. Release hygiene (unchanged)

| ID | Disposition |
| --- | --- |
| G22 stale UAT wording | **REQUIRED BEFORE RELEASE** |
| G23 evidence sanitization | **REQUIRED BEFORE RELEASE** |

## 6. Stop boundary

G21 investigation **CLOSED** for PSS. Production Kiro remains V2+`--trust-tools`. Follow-ups require separate approval (Paseo Ecosystem / Flowly@V3, optional daemon restart, Kiro real-task retest). **Không** phát hành v1.0.0.

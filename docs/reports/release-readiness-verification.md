# PSS Release Readiness Verification

> Cập nhật: license/portability đã RESOLVED và exposure lịch sử đã được đánh giá chi tiết trong [UAT-05](UAT-05-final-acceptance.md). Các dòng bên dưới là kết quả tại baseline `2daccde`.

**Recommendation** — **CONDITIONAL GO** for user Final Acceptance of PSS v1.0.0 (no tag/publish in this lượt).  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `5c1105c` → commit of this package  
**Regression** — `python3 -m unittest discover -s tests -v` → **8/8 PASS**

## 1. Scope

Completed independently executable release-readiness work without expanding architecture, reopening closed milestones, changing Paseo production config, restarting the daemon, modifying Flowly, or writing golang-core.

Deliverables: [Negative Selection](negative-skill-selection-verification.md) · [License/Portability](license-portability-audit.md) · this report · updated [FINAL-acceptance](FINAL-acceptance.md) · [STATE](../STATE.md) · [Gap Register](release-gap-register.md).

## 2. Consolidated acceptance matrix

| Area | Result | Notes |
| --- | --- | --- |
| Workspace onboarding | **PASS** | Real Project Pilot onboarding PASS; `tools/workspace.py` regression covered |
| Skill discovery / installation / lifecycle | **PASS** (with notes) | Shared Global Management Skill verified; project skill install via upstream skills CLI; lifecycle smoke PASS |
| Native selection + progressive loading | **Qualified PASS** | Cursor/Codex/Antigravity demonstrated selection/loading on relevant tasks; Antigravity catalog lacks independent ACP protocol capture → **Qualified PASS** ([antigravity-real-task-verification](antigravity-real-task-verification.md)) |
| Negative selection | **PASS** | Codex/Cursor/Antigravity: unrelated task did not load `golang-security` body/refs |
| License and portability | **PASS** (UAT-05) | MIT preserved; golang-core `e98c9b7` lock portable and restorable |
| Provider limitations | **Documented** | See matrix below — **not** user-accepted unless separately approved |
| Documentation consistency (G22) | **PASS** (this package) | Current-state claims reconciled; historical reports preserved |
| Evidence hygiene (G23) | **PASS** (working tree) | Tracked evidence sanitized; **historical git exposure** assessed separately — no history rewrite |

### Provider support (current)

| Provider | Discovery / selection (summary) | Classification |
| --- | --- | --- |
| Codex (native / Paseo) | Project `.agents` usable; negative selection PASS | **PASS** for measured surfaces |
| Cursor (native / Paseo) | G05/G06 RESOLVED; negative selection PASS | **PASS** for measured surfaces |
| Antigravity (Paseo) | Real-task autonomy PASS on runtime tool evidence; catalog protocol not independently captured | **Qualified PASS** |
| Kiro CLI Native V3 | `.agents` discovery/load supported | **PASS** (native) |
| Kiro ACP V3 | Discovery/load verified | **PASS** (direct ACP) |
| Kiro via Paseo (production) | Rolled back to ACP V2 + `--trust-tools`; `.agents` shared-path discovery limitation | **DEFERRED / limitation** — G21 **CLOSED**; autonomy **NOT VERIFIED** |
| Flowly under Kiro ACP V3 | Observed tool absence; cause unverified | **DEFERRED** (Paseo Ecosystem) — not an incompatibility claim |

## 3. UAT-03 / UAT-04 actual results (pilot project)

Recorded on golang-core docs (not copied into PSS to avoid republishing private findings):

| Gate | Pilot verdict | PSS reflection |
| --- | --- | --- |
| UAT-03 Skill install (`golang-security` v1.2.2) | **CONDITIONAL GO** — install OK; lock used local temp source; native session discovery NOT VERIFIED in that install lượt | Later provider runs closed many discovery gaps; lock portability still open |
| UAT-04 Backend login security review | Completed read-only review with findings; no auth-bypass/SQLi evidence claimed in pilot report | PSS does not re-publish private finding detail; Antigravity re-verification used for skill-application evidence |

## 4. G22 / G23

| ID | Disposition after this package |
| --- | --- |
| G22 | **RESOLVED** for current-state docs (README/STATE/gap/FINAL/provider notes). Historical milestone wording left intact where historical. |
| G23 | **RESOLVED** for current tracked tree sanitization. Historical commits may still contain pre-sanitization evidence → **historical exposure assessment** below; rewrite needs separate approval. |

### Historical exposure assessment (no rewrite)

Public git history prior to this commit may still contain usernames, absolute home paths, session/workspace IDs, and detailed pilot security narratives in evidence blobs. Mitigations without history rewrite: keep working tree clean going forward; optional future approved history scrub / evidence purge. **Not** classified as user-accepted limitation.

## 5. Remaining blockers / open items before claiming unconditional v1.0.0

1. **User Final Acceptance** of v1.0.0 (governance) — still required.  
2. ~~golang-core `skills-lock.json` portability remediation~~ — **RESOLVED** at golang-core `e98c9b7` (UAT-05).  
3. **Proposed ACCEPTED LIMITATION candidates** (need explicit user approval): Kiro-via-Paseo shared-path discovery under current production launch; Antigravity catalog protocol gap; skills CLI omitting root `LICENSE` beside copied skill; deferred Desktop pickers (G09/G10); Kiro nested CWD (G08); physical machine portability Path-B.  
4. **DEFERRED**: Flowly@Kiro ACP V3 root-cause (Paseo Ecosystem); Kiro autonomous real-task via Paseo.  
5. **Historical G23 exposure** in git history — decision pending (no force-push/rewrite without approval).

## 6. Explicit non-actions

No release tag, no publication, no Paseo config change, no daemon restart, no golang-core source edits, no provider adapters/symlinks, no milestone reopen.

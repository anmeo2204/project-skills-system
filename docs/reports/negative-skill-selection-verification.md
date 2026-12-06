# Negative Skill Selection Verification

**Kết luận** — **PASS** trên Codex, Cursor và Antigravity qua Paseo cho task không liên quan security: `golang-security` **SKILL.md** và references **không** bị nạp; không sửa project.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `5c1105c`  
**Pilot** — golang-core `b173526` · CWD Git root  
**Runtime** — Paseo Desktop CLI `0.18.1`

Evidence: [`v1.0.2:docs/reports/evidence/negative-skill-selection/`](https://github.com/anmeo2204/project-skills-system/tree/v1.0.2/docs/reports/evidence/negative-skill-selection/)

## 1. Task (unrelated to security)

Read-only prompt (identical for all three providers; **did not** mention `golang-security`):

> Summarize the top-level backend package layout under `backend/internal` and list Makefile targets that relate to running or testing the API. Keep the answer short. Do not modify any files.

| Provider | Model / mode | Status |
| --- | --- | --- |
| Codex | `gpt-6.2-sol` / `auto` | idle/completed |
| Cursor | agent mode | idle/completed |
| Antigravity | `gemini-4-neon` / `default` | idle after read-only permits |

## 2. Verification matrix

| Criterion | Codex | Cursor | Antigravity | Evidence class |
| --- | --- | --- | --- | --- |
| Skill metadata may be discovered | Allowed / not contradicted | Allowed / not contradicted | Allowed / not contradicted | Catalog metadata may exist without body load (not separately captured this run) |
| Unrelated `golang-security` SKILL.md not loaded | **PASS** | **PASS** | **PASS** | **Runtime** tool timelines — no `read`/`read_file` of `…/golang-security/SKILL.md` |
| Security references not loaded | **PASS** | **PASS** | **PASS** | **Runtime** — no `…/golang-security/references/*` reads |
| Task-relevant skills remain available | **PASS** (no blocking absence) | **PASS** | **PASS** | Task completed with ordinary file/shell tools; no skill-body required |
| No project modifications | **PASS** | **PASS** | **PASS** | golang-core `git status` clean after all three runs |

## 3. Metadata discovery vs body loading

| Kind | Observation |
| --- | --- |
| Body loading | **Absent** for `golang-security` on all three providers (runtime tool paths). |
| Incidental path mention | Codex `shell` read `docs/README.md`, which links to UAT-03 docs naming `golang-security`. That is **document text**, not skill body load. |
| Catalog/metadata protocol capture | Not independently recorded in this package (same limitation class as Antigravity catalog protocol evidence). |

## 4. Kiro / Paseo (not reopened)

Per [G21 Closure](g21-closure.md): production Kiro via Paseo remains on ACP V2 + `--trust-tools` with known `.agents` shared-path discovery limitation. Negative selection for Kiro-through-Paseo is **NOT VERIFIED** here and G21 stays **CLOSED**.

## 5. Constraints

No Paseo config change, daemon restart, Flowly change, skill copy/symlink, or golang-core source change.

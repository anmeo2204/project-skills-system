# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | G21 CLOSED · Antigravity real-task PASS · chờ review |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | G21 closure (giữ rollback production) + Antigravity real-task verify. Không đổi Paseo config / daemon / Flowly / golang-core. |
| Gates | UAT-01 GO · G21 **CLOSED** · G21.1 CONDITIONAL · G21.2 NO-GO (rolled back) · Antigravity real-task **PASS** · G22/G23 REQUIRED BEFORE RELEASE · UAT-03 AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Review [G21 Closure](reports/g21-closure.md) và [Antigravity Real Task](reports/antigravity-real-task-verification.md). Flowly@ACP-V3 → task Paseo Ecosystem riêng (chưa duyệt). |
| Stop boundary | Sau báo cáo G21 closure + Antigravity. Không v1.0.0. Không daemon restart. |
| Git Authorization | Commit/push báo cáo + evidence đã sanitize lên PSS `main`. Không commit golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01; pilot onboarding; shared Global Management Skill; Extended native; G21; G21.1; G21.2 (migrate attempt + rollback).
- G21 closure: support matrix recorded; Flowly@V3 deferred without incompatibility claim; production config preserved.
- Antigravity via Paseo on golang-core: catalog + autonomous Backend Login Security Review **PASS** (read-only).

## Pending tasks

- Flowly MCP trên Kiro ACP V3 — deferred Paseo Ecosystem task; `restartRequiredPaths` / post-rollback Flowly invoke vẫn pending.
- Kiro autonomous real-task skill selection through Paseo — **not verified**.
- G22/G23 documentation/evidence hygiene — REQUIRED BEFORE RELEASE.
- UAT-03 / UAT-04 / Final Acceptance / v1.0.0 — chưa được phép.

## Verification evidence

- [G21 Closure](reports/g21-closure.md)
- [Antigravity Real Task Verification](reports/antigravity-real-task-verification.md)
- Evidence: `docs/reports/evidence/g21-closure-antigravity/`
- [G21.2 Production Verification](reports/g21-2-kiro-acp-v3-production-verification.md)
- [G21.1 Preflight](reports/g21-kiro-acp-v3-remediation-preflight.md)
- [G21 Verification](reports/kiro-acp-engine-verification.md)

## Blockers

- Production Kiro vẫn Case B (`.agents` Discovery limitation) theo quyết định giữ rollback.
- Flowly@ACP-V3 root cause unverified — deferred, not an incompatibility claim.
- G22/G23 REQUIRED BEFORE RELEASE.
- UAT-03 / v1.0.0 chờ phê duyệt.

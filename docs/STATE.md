# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | G21.2 migration NO-GO — rolled back; chờ follow-up Flowly@ACP-V3 |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | G21.2 controlled migration đã chạy và rollback. Production Kiro launch = baseline `--trust-tools`. |
| Gates | UAT-01 GO · G21 CONFIRMED · G21.1 CONDITIONAL · G21.2 **NO-GO** (Flowly FAIL, rolled back) · G22/G23 REQUIRED BEFORE RELEASE · UAT-03 AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Review [G21.2 Verification](reports/g21-2-kiro-acp-v3-production-verification.md). Quyết định follow-up Flowly injection trên ACP V3 (có thể cần daemon restart — chưa duyệt). |
| Stop boundary | Sau G21.2 report. Không giữ V3 production. Không v1.0.0. |
| Git Authorization | Commit/push báo cáo + evidence đã sanitize lên PSS `main`. Không commit golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01; pilot onboarding; shared Global Management Skill; Extended native; G21; G21.1.
- G21.2: temporary V3 migrate + reload; skill discovery/load PASS; Flowly FAIL; **rollback PASS**.

## Pending tasks

- Follow-up Flowly MCP trên Kiro ACP V3 (không mở lại milestone đã đóng).
- G22/G23 documentation/evidence hygiene — REQUIRED BEFORE RELEASE.
- UAT-03 / UAT-04 / Final Acceptance / v1.0.0 — chưa được phép.

## Verification evidence

- [G21.2 Production Verification](reports/g21-2-kiro-acp-v3-production-verification.md)
- Evidence: `docs/reports/evidence/g21-2-kiro-acp-v3-prod/`
- [G21.1 Preflight](reports/g21-kiro-acp-v3-remediation-preflight.md)
- [G21 Verification](reports/kiro-acp-engine-verification.md)

## Blockers

- Production Kiro vẫn Case B (`.agents` Discovery FAIL) sau rollback có chủ đích.
- Flowly tools không xuất hiện trên Kiro ACP V3 trong cửa sổ thử — chặn giữ V3.
- G22/G23 REQUIRED BEFORE RELEASE.
- UAT-03 / v1.0.0 chờ phê duyệt.

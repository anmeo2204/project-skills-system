# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | G21.1 Kiro ACP V3 Remediation Preflight — chờ duyệt migrate production |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | G21 verification + G21.1 preflight (read-only / isolated). Không áp dụng config Paseo. |
| Gates | UAT-01 GO · Extended native PASS · G21 root cause CONFIRMED · G21.1 CONDITIONAL GO (migrate) · Flowly@ACP-V3 E2E outstanding · UAT-03 AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [G21.1 Preflight](reports/g21-kiro-acp-v3-remediation-preflight.md); duyệt áp dụng diff Paseo Kiro hoặc giữ fallback CLI native. |
| Stop boundary | Sau preflight. Không đổi production Paseo, không restart daemon, không UAT-03/v1.0.0. |
| Git Authorization | Commit/push báo cáo + evidence sanitize lên PSS `main`. Không commit golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01; Real Project Pilot onboarding; Shared Global Management Skill; Extended native Kiro/Antigravity.
- [G21 Kiro ACP Engine Verification](reports/kiro-acp-engine-verification.md) (`2dcd279`).
- [G21.1 Remediation Preflight](reports/g21-kiro-acp-v3-remediation-preflight.md) — ACP V3 skill load PASS; Flowly E2E blocked in isolation.

## Pending tasks

- Duyệt/áp dụng Paseo Kiro `--agent-engine v3` (gỡ `--trust-tools`) + checklist Flowly.
- UAT-03 / UAT-04 / Final Acceptance — chưa được phép.

## Verification evidence

- [G21.1 Preflight](reports/g21-kiro-acp-v3-remediation-preflight.md)
- Evidence: `docs/reports/evidence/g21-1-kiro-acp-v3-preflight/`
- [G21 Verification](reports/kiro-acp-engine-verification.md)
- Evidence: `docs/reports/evidence/g21-kiro-acp-engine/`

## Blockers

- Flowly MCP trên ACP V3 chưa đo end-to-end (isolated blocked; cần session sau migrate hoặc daemon cô lập).
- Production vẫn Case B cho đến khi duyệt đổi config.
- UAT-03 / v1.0.0 chờ phê duyệt.

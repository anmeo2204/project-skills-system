# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Real Project Pilot (UAT-02–04) |
| Current task | G21 Kiro ACP Engine Verification — chờ review remediation Paseo |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | Preflight CONDITIONAL GO. Shared Global Management Skill đã cài. Extended native PASS. Investigation + G21 ACP engine verification (read-only) đã ghi. |
| Gates | UAT-01 GO · UAT-02 Onboarding PASS · Extended native PASS · G21 root cause CONFIRMED · Paseo production vẫn default-ACP FAIL · UAT-03 AWAITING_APPROVAL · v1.0.0 AWAITING FINAL ACCEPTANCE |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng review [G21 Verification](reports/kiro-acp-engine-verification.md); duyệt đổi Paseo launch `--agent-engine v3` (và gỡ `--trust-tools`) hoặc chấp nhận fallback CLI native cho UAT-03. |
| Stop boundary | Sau báo cáo G21. Không áp dụng config Paseo, không mở UAT-03/UAT-04, không phát hành v1.0.0. |
| Git Authorization | Commit và push báo cáo + evidence sanitize lên PSS `main`. Không commit/push golang-core. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, UAT-00, UAT-01 (G05/G06 RESOLVED, cleanup, regression 8/8, closure GO).
- Real Project Pilot Preflight / Onboarding trên golang-core; Shared Global Management Skill install.
- Extended verification Kiro/Antigravity native shared-path PASS.
- [Kiro Runtime Discovery Investigation](reports/kiro-runtime-discovery-investigation.md).
- [G21 Kiro ACP Engine Verification](reports/kiro-acp-engine-verification.md) — A/B/C trên golang-core `b173526`.

## Pending tasks

- Review G21; duyệt remediation Paseo hoặc limitation + UAT-03 CLI native.
- UAT-03 / UAT-04 chờ phê duyệt phạm vi.
- Final Acceptance / v1.0.0 — chưa được phép.

## Verification evidence

- [G21 Kiro ACP Engine Verification](reports/kiro-acp-engine-verification.md)
- Evidence: `docs/reports/evidence/g21-kiro-acp-engine/`
- [Kiro Runtime Discovery Investigation](reports/kiro-runtime-discovery-investigation.md)
- [Extended Global Management Skill Verification](reports/global-management-skill-extended-verification.md)
- [UAT-01 Closure](reports/UAT-01-closure.md)

## Blockers

- Paseo production Kiro command vẫn default ACP (hành vi Case B) — Discovery `.agents` FAIL cho đến khi duyệt đổi launch.
- ACP v3 không chấp nhận `--trust-tools` (Flowly) — cần phương án trust riêng nếu giữ Flowly.
- UAT-03 / v1.0.0 chờ phê duyệt.

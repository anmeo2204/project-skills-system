# Release Gap Register

Cập nhật sau [UAT-05B](UAT-05B-history-remediation-preflight.md) · [UAT-05](UAT-05-final-acceptance.md) · [Release Readiness Verification](release-readiness-verification.md) · [G21 Closure](g21-closure.md) · [UAT-01 Closure](UAT-01-closure.md)

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Chặn phát hành đến khi xử lý hoặc chấp nhận tường minh |
| REQUIRED BEFORE RELEASE | Tiêu chí bắt buộc trước release |
| ACCEPTED LIMITATION | Limitation đã ghi và được user chấp nhận tường minh (L1–L9, 2026-12-04; xem UAT-05) |
| PROPOSED ACCEPTED LIMITATION | Đề xuất chấp nhận — **chưa** được user duyệt (hiện chỉ còn G23-HIST ở dạng quyết định riêng) |
| DEFERRED IMPROVEMENT | Hoãn lại |
| RESOLVED | Đã PASS / xử lý |
| NOT VERIFIED | Chưa PASS |
| CLOSED | Điều tra/đóng trong phạm vi đã ghi |
| QUALIFIED PASS | Đạt với ràng buộc evidence đã ghi |

## Sổ đăng ký

| ID | Mục | Phân loại | Ghi chú |
| --- | --- | --- | --- |
| G01–G04 | Lifecycle, runtime, Antigravity global, Kiro symlink | RESOLVED | M3–M4 |
| G05 | Cursor Global Management Skill | **RESOLVED** | ALT-3 |
| G06 | Cursor Native Skill Discovery | **RESOLVED** | UAT-01 |
| G07 | Cursor ACP Loading | RESOLVED | M6 |
| G08 | Kiro nested CWD | **ACCEPTED LIMITATION** (L5, user 2026-12-04) | Workaround Git root |
| G09 | Antigravity Picker | **ACCEPTED LIMITATION** (L6) | Deferred surface |
| G10 | Cursor Desktop / Picker | **ACCEPTED LIMITATION** (L6) | Deferred surface |
| G11 | Portability máy vật lý | **ACCEPTED LIMITATION** (L7) | Path-B only |
| G12–G14 | Catalog biến động; conflict ngữ nghĩa; token estimate | **ACCEPTED LIMITATION** (L8) | — |
| G15 | Lifecycle smoke + isolation | **RESOLVED** | |
| G16 | architecture.md | **RESOLVED** | |
| G17–G18 | Lịch sử matrix; stack markers | **ACCEPTED LIMITATION** (L9) | — |
| G19 | v1.0.0 chưa duyệt | RELEASE BLOCKER (governance) | AWAITING FINAL ACCEPTANCE |
| G20 | Regression | **RESOLVED** | 8/8 PASS (reconfirmed release-readiness) |
| G21 | Paseo / Kiro ACP Discovery trên `.agents` | **CLOSED** | Production remains V2+`--trust-tools`; see closure matrix |
| G21.1 | Migrate plan V3 + Flowly | CONDITIONAL GO (plan) | |
| G21.2 | Production V3 migrate | **NO-GO** (rolled back) | Flowly cause unverified; deferred Ecosystem task. Kiro-via-Paseo limitation user-accepted as L1/L2/L4 |
| G21-AGY | Antigravity real-task | **QUALIFIED PASS** | Runtime load PASS; catalog protocol not independently captured. User-accepted as L3 |
| G21-NEG | Negative skill selection | **RESOLVED** | Codex/Cursor/Antigravity PASS |
| G21-LIC | License/portability golang-security | **RESOLVED** | golang-core `e98c9b7`: lock GitHub-sourced, commit ghim, MIT tại `.agents/licenses/` ([UAT-05](UAT-05-final-acceptance.md)) |
| G22 | Stale current-state UAT wording | **RESOLVED** | Current docs reconciled in release-readiness package |
| G23 | Evidence sanitization (working tree) | **RESOLVED** | Tracked evidence sanitized; historical git exposure separate — no rewrite |
| G23-HIST | Historical evidence in prior commits (repo PUBLIC) | **PENDING** production remediation approval | Option B (targeted scrub) chosen. Dry run PASS in isolated clone: [UAT-05B](UAT-05B-history-remediation-preflight.md). No production rewrite/force-push yet. Not user-accepted as a limitation |

## Cổng

| Cổng | Trạng thái |
| --- | --- |
| UAT-01 | GO |
| UAT-02 Pilot | Onboarding PASS; UAT-03 CONDITIONAL; UAT-04 completed (pilot docs) |
| Release readiness | **CONDITIONAL GO** |
| UAT-05 Final Acceptance report | **CONDITIONAL GO** — [report](UAT-05-final-acceptance.md) |
| v1.0.0 Release | AWAITING FINAL ACCEPTANCE |

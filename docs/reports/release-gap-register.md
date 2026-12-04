# Release Gap Register

Cập nhật sau [UAT-05](UAT-05-final-acceptance.md) · [Release Readiness Verification](release-readiness-verification.md) · [G21 Closure](g21-closure.md) · [UAT-01 Closure](UAT-01-closure.md)

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Chặn phát hành đến khi xử lý hoặc chấp nhận tường minh |
| REQUIRED BEFORE RELEASE | Tiêu chí bắt buộc trước release |
| ACCEPTED LIMITATION | Limitation đã ghi / chấp nhận trong phạm vi |
| PROPOSED ACCEPTED LIMITATION | Đề xuất chấp nhận — **chưa** được user duyệt |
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
| G08 | Kiro nested CWD | PROPOSED ACCEPTED LIMITATION | Workaround Git root — needs explicit acceptance |
| G09 | Antigravity Picker | DEFERRED / PROPOSED ACCEPTED LIMITATION | — |
| G10 | Cursor Desktop / Picker | DEFERRED / PROPOSED ACCEPTED LIMITATION | — |
| G11 | Portability máy vật lý | PROPOSED ACCEPTED LIMITATION | Path-B only |
| G12–G14 | Catalog biến động; conflict ngữ nghĩa; token estimate | PROPOSED ACCEPTED LIMITATION | — |
| G15 | Lifecycle smoke + isolation | **RESOLVED** | |
| G16 | architecture.md | **RESOLVED** | |
| G17–G18 | Lịch sử matrix; stack markers | PROPOSED ACCEPTED LIMITATION | — |
| G19 | v1.0.0 chưa duyệt | RELEASE BLOCKER (governance) | AWAITING FINAL ACCEPTANCE |
| G20 | Regression | **RESOLVED** | 8/8 PASS (reconfirmed release-readiness) |
| G21 | Paseo / Kiro ACP Discovery trên `.agents` | **CLOSED** | Production remains V2+`--trust-tools`; see closure matrix |
| G21.1 | Migrate plan V3 + Flowly | CONDITIONAL GO (plan) | |
| G21.2 | Production V3 migrate | **NO-GO** (rolled back) | Flowly cause unverified; deferred Ecosystem task |
| G21-AGY | Antigravity real-task | **QUALIFIED PASS** | Runtime load PASS; catalog protocol not independently captured |
| G21-NEG | Negative skill selection | **RESOLVED** | Codex/Cursor/Antigravity PASS |
| G21-LIC | License/portability golang-security | **RESOLVED** | golang-core `e98c9b7`: lock GitHub-sourced, commit ghim, MIT tại `.agents/licenses/` ([UAT-05](UAT-05-final-acceptance.md)) |
| G22 | Stale current-state UAT wording | **RESOLVED** | Current docs reconciled in release-readiness package |
| G23 | Evidence sanitization (working tree) | **RESOLVED** | Tracked evidence sanitized; historical git exposure separate — no rewrite |
| G23-HIST | Historical evidence in prior commits (repo PUBLIC) | PROPOSED ACCEPTED LIMITATION / decision pending | Exposure confirmed: paths, file URI, UUID, private pilot findings F-01..F-06; no credentials. Options A/B/C in UAT-05; no force-push without approval |

## Cổng

| Cổng | Trạng thái |
| --- | --- |
| UAT-01 | GO |
| UAT-02 Pilot | Onboarding PASS; UAT-03 CONDITIONAL; UAT-04 completed (pilot docs) |
| Release readiness | **CONDITIONAL GO** |
| UAT-05 Final Acceptance report | **CONDITIONAL GO** — [report](UAT-05-final-acceptance.md) |
| v1.0.0 Release | AWAITING FINAL ACCEPTANCE |

# Release Gap Register

Cập nhật sau [PSS-20](../decisions.md#pss-20--release-authorization-v100-và-chuyển-sang-a4) · [PSS-19](../decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred) · [UAT-05C](UAT-05C-production-history-remediation.md) · [UAT-05B](UAT-05B-history-remediation-preflight.md) · [UAT-05](UAT-05-final-acceptance.md) · [Release Readiness Verification](release-readiness-verification.md) · [G21 Closure](g21-closure.md) · [UAT-01 Closure](UAT-01-closure.md)

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Chặn phát hành đến khi xử lý hoặc chấp nhận tường minh |
| REQUIRED BEFORE RELEASE | Tiêu chí bắt buộc trước release |
| ACCEPTED LIMITATION | Limitation đã ghi và được user chấp nhận tường minh (L1–L9, 2026-12-04; xem UAT-05) |
| PROPOSED ACCEPTED LIMITATION | Đề xuất chấp nhận đang chờ người dùng duyệt |
| DEFERRED IMPROVEMENT | Hoãn lại |
| RESOLVED | Đã PASS / xử lý |
| NOT VERIFIED | Chưa PASS |
| CLOSED | Điều tra/đóng trong phạm vi đã ghi |
| QUALIFIED PASS | Đạt với ràng buộc evidence đã ghi |
| OPEN / DEFERRED SECURITY RISK | Rủi ro chưa khắc phục, người dùng quyết định không chặn phát hành. Không phải trạng thái đã xử lý |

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
| G19 | Phát hành v1.0.0 (governance) | **RESOLVED** | `v1.0.0` phát hành tại `b5b0c70` ([PSS-20](../decisions.md#pss-20--release-authorization-v100-và-chuyển-sang-a4)). [Release](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.0) |
| G20 | Regression | **RESOLVED** | 8/8 PASS (reconfirmed release-readiness) |
| G21 | Paseo / Kiro ACP Discovery trên `.agents` | **CLOSED** | Production remains V2+`--trust-tools`; see closure matrix |
| G21.1 | Migrate plan V3 + Flowly | CONDITIONAL GO (plan) | |
| G21.2 | Production V3 migrate | **NO-GO** (rolled back) | Flowly cause unverified; deferred Ecosystem task. Kiro-via-Paseo limitation user-accepted as L1/L2/L4 |
| G21-AGY | Antigravity real-task | **QUALIFIED PASS** | Runtime load PASS; catalog protocol not independently captured. User-accepted as L3 |
| G21-NEG | Negative skill selection | **RESOLVED** | Codex/Cursor/Antigravity PASS |
| G21-LIC | License/portability golang-security | **RESOLVED** | golang-core `e98c9b7`: lock GitHub-sourced, commit ghim, MIT tại `.agents/licenses/` ([UAT-05](UAT-05-final-acceptance.md)) |
| G22 | Stale current-state UAT wording | **RESOLVED** | Current docs reconciled in release-readiness package |
| G23 | Evidence sanitization (working tree) | **RESOLVED** | Tracked evidence sanitized. Production history remediation recorded under G23-HIST. |
| G23-HIST | Historical evidence in prior commits (repo PUBLIC) | **REACHABLE HISTORY RESOLVED** | Option B executed: `main` `8a8b8b6`→`1000244`, tree identical, 12/12 safety gates PASS, 0 sensitive reachable blobs. Third-party copies may persist. [UAT-05C](UAT-05C-production-history-remediation.md) |
| G23-CRED | Pilot dev seed credential exposed in public history | **OPEN / DEFERRED SECURITY RISK** | Không còn là release gate (PSS-19). Chưa xác minh credential đã vô hiệu. Thuộc golang-core, PSS không truy cập hay sửa. Không tuyên bố đã khắc phục |
| G23-GHCACHE | GitHub cache / unreachable-object cleanup | **OPEN / DEFERRED SECURITY RISK** | Không còn là release gate (PSS-19). Yêu cầu Support đã soạn, **NOT SUBMITTED**. Commit cũ còn truy cập qua SHA trực tiếp. Không tuyên bố đã purge. [UAT-05C](UAT-05C-production-history-remediation.md#6-yêu-cầu-github-support-đã-soạn-chưa-gửi) |

## Cổng

| Cổng | Trạng thái |
| --- | --- |
| UAT-01 | GO |
| UAT-02 Pilot | Onboarding PASS; UAT-03 CONDITIONAL; UAT-04 completed (pilot docs) |
| Release readiness | **CONDITIONAL GO** |
| UAT-05 Final Acceptance report | **CONDITIONAL GO** — [report](UAT-05-final-acceptance.md) |
| Technical Acceptance | **CONDITIONAL GO** · L1–L9 **ACCEPTED** |
| Security Closure | **DEFERRED** · G23-CRED và G23-GHCACHE là OPEN / DEFERRED SECURITY RISKS, không chặn phát hành (PSS-19) |
| Final Acceptance | **APPROVED WITH CONDITIONS** at A2 |
| Release Authorization | **GRANTED** (PSS-20) · `v1.0.0` **PUBLISHED** |

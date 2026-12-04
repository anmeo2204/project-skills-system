# Release Gap Register

Cập nhật sau [G21.1 Preflight](g21-kiro-acp-v3-remediation-preflight.md) · [G21 Verification](kiro-acp-engine-verification.md) · [UAT-01 Closure](UAT-01-closure.md)

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Chặn phát hành đến khi xử lý hoặc chấp nhận tường minh |
| REQUIRED BEFORE RELEASE | Tiêu chí bắt buộc trước release |
| ACCEPTED LIMITATION | Limitation đã ghi / chấp nhận trong phạm vi |
| DEFERRED IMPROVEMENT | Hoãn lại |
| RESOLVED | Đã PASS / xử lý |
| NOT VERIFIED | Chưa PASS |

## Sổ đăng ký

| ID | Mục | Phân loại | Ghi chú |
| --- | --- | --- | --- |
| G01–G04 | Lifecycle, runtime, Antigravity global, Kiro symlink | RESOLVED | M3–M4 |
| G05 | Cursor Global Management Skill | **RESOLVED** | ALT-3 Steps 1–3 PASS + cleanup |
| G06 | Cursor Native Skill Discovery | **RESOLVED** | UAT-01 PASS |
| G07 | Cursor ACP Loading | RESOLVED | M6 |
| G08 | Kiro nested CWD | DEFERRED / limitation | Workaround Git root |
| G09 | Antigravity Picker | DEFERRED | — |
| G10 | Cursor Desktop / Picker | DEFERRED | — |
| G11 | Portability máy vật lý | ACCEPTED LIMITATION (đề xuất) | Path-B only |
| G12–G14 | Catalog biến động; conflict ngữ nghĩa; token estimate | ACCEPTED LIMITATION | — |
| G15 | Lifecycle smoke + isolation | **RESOLVED** | Isolated HOME/npm/XDG |
| G16 | architecture.md | **RESOLVED** | — |
| G17–G18 | Lịch sử matrix; stack markers | ACCEPTED LIMITATION | — |
| G19 | v1.0.0 chưa duyệt | RELEASE BLOCKER (governance) | AWAITING FINAL ACCEPTANCE |
| G20 | Regression | RESOLVED | 8/8 PASS |
| G21 | Paseo / Kiro ACP Discovery trên `.agents` | **CONFIRMED gap on default ACP** · **PASS on ACP v3 catalog+load** | G21 + G21.1: V3 load PASS; production vẫn `--trust-tools` ⇒ V2 |
| G21.1 | Paseo migrate Kiro ACP → V3 + Flowly | **CONDITIONAL GO** (chưa áp dụng) | Diff: gỡ `--trust-tools`, thêm `--agent-engine v3`; Flowly E2E outstanding — [preflight](g21-kiro-acp-v3-remediation-preflight.md) |
| G22 | Stale historical UAT wording vs current G05/G21 | ACCEPTED LIMITATION (docs hygiene) | Không reopen milestone đã GO; trỏ báo cáo mới |
| G23 | Evidence path/PII residual in streams | ACCEPTED LIMITATION (pilot) | Email/token redacted; home paths may remain |

## Cổng

| Cổng | Trạng thái |
| --- | --- |
| UAT-01 | GO |
| UAT-02 Entry | READY (pilot đang chạy) |
| UAT-03 | AWAITING_APPROVAL |
| v1.0.0 Release | AWAITING FINAL ACCEPTANCE |

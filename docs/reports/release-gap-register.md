# Release Gap Register — UAT-00

Baseline: `8ce2858` · 2026-12-04 (Asia/Ho_Chi_Minh)

## Thang phân loại

| Mã | Ý nghĩa |
| --- | --- |
| RELEASE BLOCKER | Ngăn UAT-01 / phát hành cho đến khi xử lý hoặc người dùng chấp nhận rủi ro tường minh |
| REQUIRED BEFORE RELEASE | Thuộc tiêu chí Required Verification Before Release; không tự miễn |
| ACCEPTED LIMITATION | Đã ghi trong Closure/PSS và được người dùng chấp nhận trong phạm vi đã nêu, hoặc là giới hạn thiết kế có evidence |
| DEFERRED IMPROVEMENT | Cải tiến tương thích hoặc coverage; không thuộc Required Before Release hiện hành |
| RESOLVED | Điều kiện mở trước đó đã có evidence sau milestone |
| NOT VERIFIED | Đã thử hoặc còn thiếu; chưa có PASS |

## Sổ đăng ký

| ID | Mục | Nguồn | Phân loại | Evidence hiện tại | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| G01 | Skills CLI lifecycle + restore với CLI cố định | M0 CONDITIONAL | RESOLVED | [M3 Closure](M3-closure.md) GO | — |
| G02 | Runtime 4 agent + Paseo workflow | M0 CONDITIONAL | RESOLVED (phạm vi đã đo) | [M4 Closure](M4-closure.md); PSS-14 chấp nhận CONDITIONAL còn lại | Gaps riêng G05–G08 |
| G03 | Antigravity CLI global destinations | M0 → M4 | RESOLVED | M4 hai đích `.gemini/config/skills` và `antigravity-cli/skills` | — |
| G04 | Kiro symlink đọc canonical | M0 → M4 | RESOLVED | M4 Kiro V3 sau login; symlink phương án thử | Nested CWD → G08 |
| G05 | Cursor Global Management Skill Distribution | M0/M4/M6 Required | REQUIRED BEFORE RELEASE · NOT VERIFIED | M4 BLOCKED/PARTIAL; M6 NOT VERIFIED ([Compatibility Backlog](compatibility-backlog.md)) | Không tự miễn |
| G06 | Cursor Native Skill Discovery (catalog/picker/Desktop) | M4/M6 Required | REQUIRED BEFORE RELEASE · PARTIAL | M6 tool-glob trong workspace PASS một phần; catalog/picker/Desktop thiếu | Không đánh PASS đủ |
| G07 | Cursor Loading qua ACP | M4 PARTIAL → M6 | RESOLVED | M6 Paseo ACP đọc `SKILL.md` + thẻ đúng | Lịch sử M4 giữ PARTIAL |
| G08 | Kiro nested CWD discovery | M4 Deferred | DEFERRED IMPROVEMENT · ACCEPTED LIMITATION (workaround) | Git root + AGENTS service | PSS-14 deferred |
| G09 | Antigravity interactive Picker | M4 Deferred | DEFERRED IMPROVEMENT | Slash/catalog đã đo | — |
| G10 | Cursor Desktop / interactive Picker | M4/M6 Deferred | DEFERRED IMPROVEMENT | CLI/ACP dùng cho workflow | — |
| G11 | Cross-machine portability vật lý | M6 PARTIAL | ACCEPTED LIMITATION (đề xuất) hoặc REQUIRED nếu cam kết cứng | Copy path-B cùng host khớp | Final Acceptance nêu tùy chọn |
| G12 | Catalog/Find Skills biến động; audit chỉ sàng lọc | M0 | ACCEPTED LIMITATION | M0/M2 closures | — |
| G13 | Rules conflict chỉ cấu trúc | M5 | ACCEPTED LIMITATION | M5 Closure | Ngữ nghĩa cần người |
| G14 | Token estimate ≈4 bytes/token | M5/M6 | ACCEPTED LIMITATION | Context tool | So sánh tương đối |
| G15 | Không unit test tự động cho Skill Lifecycle | M3 | DEFERRED IMPROVEMENT | Verification thủ công/fixture M3 | Regression tự động hiện chỉ workspace + rules_knowledge |
| G16 | architecture.md “Lựa chọn còn mở” lệch PSS-07 | Docs | DEFERRED IMPROVEMENT | So decisions.md | Chỉ tài liệu |
| G17 | M4 matrix ACP Loading vs M6 PASS | Docs history | ACCEPTED LIMITATION | Không sửa Closure M4 | Reconciliation ở UAT-00 |
| G18 | Stack fixtures là marker không phải app đầy đủ | M6 R07 | ACCEPTED LIMITATION | m6-stacks | Đúng mức “compatibility markers” |
| G19 | Phát hành v1.0.0 chưa duyệt | Governance | RELEASE BLOCKER (đến khi có quyền riêng) | STATE / FINAL-acceptance | Đúng thiết kế; không phải thiếu chức năng |
| G20 | Automated regression suite | UAT-00 | RESOLVED (phạm vi hiện có) | `unittest` 7/7 OK tại `8ce2858` | Không chạy lại full provider runtime |

## Tóm tắt theo phân loại

| Phân loại | IDs |
| --- | --- |
| RELEASE BLOCKER | G19 (chờ quyền phát hành; không phải defect sản phẩm) |
| REQUIRED BEFORE RELEASE | G05, G06 |
| ACCEPTED LIMITATION | G08 (workaround), G11 (đề xuất), G12–G14, G17–G18 |
| DEFERRED IMPROVEMENT | G08–G10 (picker/desktop/nested), G15–G16 |
| RESOLVED | G01–G04, G07, G20 |
| NOT VERIFIED | G05 (và phần catalog của G06) |

## Ảnh hưởng tới UAT-01 / v1.0.0

1. **G05 và G06** vẫn là Required Before Release. UAT-01 không nên bắt đầu như thể các tiêu chí này đã PASS.
2. Người dùng có thể (a) yêu cầu bổ sung evidence trước UAT-01, hoặc (b) chấp nhận tường minh G05/G06 như ACCEPTED LIMITATION cho phạm vi v1.0.0 — đó là quyết định ngoài audit.
3. Không có RELEASE BLOCKER kỹ thuật mới ngoài việc chưa có quyền phát hành (G19).

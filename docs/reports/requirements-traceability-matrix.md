# Requirements Traceability Matrix — UAT-00

Baseline: `8ce2858` · 2026-12-04 (Asia/Ho_Chi_Minh) · Audit only. Không đổi trạng thái Closure lịch sử.

Trạng thái dùng cùng thang [Release Gap Register](release-gap-register.md): `RESOLVED`, `ACCEPTED LIMITATION`, `REQUIRED BEFORE RELEASE`, `DEFERRED IMPROVEMENT`, `NOT VERIFIED`, `RELEASE BLOCKER`.

| ID | Requirement | Milestone | Acceptance Criteria | Implementation | Verification Evidence | Current Status | Remaining Gap | Release Impact |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | Thiết kế mới, đánh giá theo nhu cầu PSS; tái sử dụng PSK/SLP phải đánh giá riêng | M0 | Kết luận có nguồn/tái lập; giả thuyết rõ trạng thái | [architecture.md](../architecture.md), PSS-01/07 | [M0 Closure](M0-closure.md), M0.1–M0.7 | RESOLVED | Không | Không chặn |
| R02 | `.agents/` Single Source of Truth; Skills/Rules/Knowledge; `AGENTS.md` entry | M0–M1, M5 | Hợp đồng + khởi tạo idempotent | [workspace.md](../workspace.md), `tools/workspace.py`, templates | [M1 Closure](M1-closure.md), unit tests | RESOLVED | Không | Không chặn |
| R03 | Native-first, progressive loading, giảm sao chép | M0, M2, M4, M6 | Bằng chứng theo agent; không nhân bản để đạt PASS | Management Skill + AGENTS refs; không Adapter/Wrapper | M2 progressive walkthrough; M4/M6 loading traces | RESOLVED (core) | Cursor catalog native vẫn PARTIAL | Limitation tài liệu nếu phát hành |
| R04 | Độc lập Paseo Runtime; đa stack | M1, M4, M6 | Workspace dùng được không qua Paseo; stack markers | Contract trung lập; fixture m6-stacks | Native pilots M4/M6; 12 stack fixtures | RESOLVED | Portability máy vật lý thứ hai PARTIAL | Limitation nếu cam kết “mọi máy” |
| R05 | Bảo toàn nội dung; phê duyệt thay đổi có evidence | M1, M3, M5, security | Không ghi đè; lifecycle có snapshot/review | workspace/rules_knowledge preserve; [skill-lifecycle.md](../skill-lifecycle.md); PSS-08 | M1/M3/M5 tests & verification | RESOLVED | Không | Không chặn |
| R06 | Đánh giá Codex, Cursor, Kiro, Antigravity theo 6 chiều | M0.5, M4, M6, UAT-01 | Matrix + workflow thực | Fixture m4-workspace; ALT-3 user-global | [M0.5](M0.5-agent-capability-matrix.md), [M4 Closure](M4-closure.md), [UAT-01 Closure](UAT-01-closure.md) | ACCEPTED LIMITATION (M4) + G05/G06 RESOLVED | Pickers/nested deferred (G08–G10) | Limitation theo đăng ký gap |
| R07 | Pilot bao phủ Common Eng, Laravel, Filament, Livewire, Go, Gin, React, Next, Angular, WP, mixed, empty | M6 | Ma trận stack + empty/mixed | `tests/fixtures/m6-stacks/` | [M6 Verification](M6-verification.md) | RESOLVED | Fixtures là marker, không phải app chạy đầy đủ | Không chặn nếu chấp nhận mức marker |
| R08 | Management Skill `manage-project-skills`: phân tích→đề xuất | M2 | Có/không ứng viên; progressive refs | `.agents/skills/manage-project-skills/` | [M2 Closure](M2-closure.md), recommendation examples | RESOLVED | Catalog upstream biến động | ACCEPTED LIMITATION (M0) |
| R09 | Ưu tiên Find Skills + Skills CLI trước khi tự xây | M0, M2, M3 | Nghiên cứu + tích hợp hướng dẫn/CLI cố định | discovery-review.md; skill-lifecycle.md; CLI 1.10.0 | M0.1/M0.2, M2, M3, M6 install/remove | RESOLVED | Không | Không chặn |
| R10 | Tiếp cận nguồn chuẩn, phân phối Management Skill, xung đột, quyền, progressive limits theo agent | M4–M6, UAT-01 | Evidence từng bề mặt | Canonical `.agents/`; symlink Kiro thử; Cursor user-global ALT-3 | M4 matrix; UAT-01 G05/G06 PASS | RESOLVED (G05/G06); DEFERRED G08–G10 | Desktop/Picker/nested còn deferred | Limitation tài liệu nếu Final Acceptance yêu cầu deferred |
| R11 | Ngoài phạm vi mặc định: Backend, DB, Dashboard, Plugin, engines riêng | M0+ | Không tự xây khi thiếu | Không có thành phần đó trong repo | Decisions PSS-07/10 | RESOLVED | Không | Không chặn |
| R12 | Workspace Initialize/Inspect | M1 | Empty, partial, conflict, symlink-safe, idempotent | `tools/workspace.py` | `tests/test_workspace.py`, M1 Closure | RESOLVED | Hard-link APFS assumption | Limitation môi trường khác APFS |
| R13 | Skill Lifecycle: install, inventory, update, remove, custom, restore | M3 | Phục hồi lỗi; bảo toàn ngoài scope | [skill-lifecycle.md](../skill-lifecycle.md) + CLI | [M3 Closure](M3-closure.md), lifecycle verification | RESOLVED | Không có unit test tự động cho lifecycle trong repo | DEFERRED IMPROVEMENT (coverage) |
| R14 | Multi-agent + Paseo compatibility | M4 | Shared workflow; 6 chiều; hướng dẫn tái lập | Fixture + reports | M4 functional/codex verification | ACCEPTED LIMITATION (PSS-14) | Gaps trong backlog | Xem gap register |
| R15 | Rules inventory/init/conflict; Knowledge inventory/init/freshness; AGENTS maintenance; context opt | M5 | Conflict/stale samples; preserve; context compare | `tools/rules_knowledge.py`, docs/rules-knowledge.md | M5 Closure/Verification, tests | RESOLVED | Conflict chỉ cấu trúc, không ngữ nghĩa | ACCEPTED LIMITATION (đã ghi M5) |
| R16 | Clean/existing pilot, token benchmark, install/uninstall, docs, RC | M6, UAT-01 | Evidence + RC; release cần duyệt riêng | User guide; UAT-01 closure | M6 Closure, [UAT-01 Closure](UAT-01-closure.md), FINAL-acceptance | UAT-01 GO; Release AWAITING FINAL ACCEPTANCE | Physical portability; deferred G08–G10 | UAT-02 + Final Acceptance |
| R17 | Concurrency lock + security policy | Bootstrap–M6 | `pss-run.lock`; không secrets; phạm vi fixture | SCHEDULE, security-model | Evidence trong closures | RESOLVED | Không | Không chặn |
| R18 | Human approval cho milestone/commit/push/release | PSS-06/09/10/14 | Không tự release v1.0.0 | STATE AWAITING_APPROVAL | Final Acceptance checklist | RESOLVED (đúng quy trình) | Chờ duyệt người dùng | Cổng phát hành |

## Ghi chú đối chiếu tài liệu

- [architecture.md](../architecture.md) mục “Lựa chọn còn mở” vẫn mang ngữ cảnh M0 dù PSS-07 đã chốt hướng; không phải lỗi chức năng nhưng là lệch tài liệu so với quyết định hiện hành.
- Capability Matrix trong [M4 Closure](M4-closure.md) vẫn ghi Cursor ACP Loading `PARTIAL`; evidence M6 bổ sung PASS cho ACP Loading mà **không** sửa lịch sử M4 (đúng ràng buộc audit).

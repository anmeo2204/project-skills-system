# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | M4 |
| Current task | Xem xét M4 Closure và các gap Discovery/Distribution |
| Development mode | Direct Agent Development theo [PSS-12](decisions.md#pss-12--direct-agent-development) |
| Approved scope | M4 |
| Pre-approved next milestones | M5, M6, theo điều kiện của [PSS-10](decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại) |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng xem [M4 Closure Report — CONDITIONAL GO](reports/M4-closure.md) cập nhật sau xác minh Kiro và quyết định về các gap Cursor global, Discovery và Picker còn mở. |
| Stop boundary | M6 Release Gate |
| Git Authorization | Bàn giao governance và thay đổi M3–M6 đã xác minh. Commit và push thông thường lên `main` của `anmeo2204/project-skills-system`. |
| Last updated | 2026-12-04 (Asia/Ho_Chi_Minh) |

## Completed tasks

- Bootstrap repository và quy trình bàn giao cho Development Schedule.
- M0.1 — Skills CLI source code và capabilities
- M0.2 — Find Skills và skills.sh
- M0.3 — Agent Skills Specification
- M0.4 — AGENTS.md Specification
- M0.5 — Agent Capability Matrix
- M0.6 — Architecture Design
- M0.7 — Security Model và Approval Policy
- Người dùng chấp nhận M0 Closure Report với kết luận `CONDITIONAL GO` và duyệt PSS-07, PSS-08 theo [PSS-09](decisions.md#pss-09--quyền-phát-triển-qua-đêm).

- M1 — Workspace Contract, AGENTS.md Template, Skills/Rules/Knowledge Contracts, Initialize và Inspect Workspace, bảo toàn nội dung, xác minh idempotency. [M1 Closure Report](reports/M1-closure.md)

- M2 — Management Skill entry point, Project Analysis, Existing Skills Inventory, Skill Gap Analysis, Find Skills Integration, Skill Evaluation, Recommendation Report, Progressive Loading. [M2 Closure Report](reports/M2-closure.md)

- Người dùng đã xem xét và chấp nhận kết quả M1 và M2, đồng thời cấp quyền phát triển roadmap còn lại. [PSS-10](decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại)

- M3 — Skills CLI verification, Safe Install, Inventory và Source Tracking, Update Check, Safe Update, Remove, Custom Skill Creation, Restore và Rollback. [M3 Closure Report](reports/M3-closure.md)

## Pending tasks

- Xử lý Cursor global và các gap catalog/picker theo từng bề mặt. Giữ các điều kiện M4 từ [M0 Closure Report](reports/M0-closure.md#kết-luận--conditional-go).

## Quyền phát triển và Git

- [PSS-10](decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại) thay thế quyền phát triển qua đêm trong PSS-09. Điều kiện chuyển milestone, giới hạn Git và thao tác tại M6 Release Gate áp dụng theo [Development Schedule](SCHEDULE.md#quyền-triển-khai-roadmap-còn-lại).
- [PSS-12](decisions.md#pss-12--direct-agent-development) áp dụng quy trình khóa và nghiệm thu hiện hành cho phiên trực tiếp. Paseo Development Runner đã tạm dừng.
- [PSS-13](decisions.md#pss-13--phương-pháp-nghiệm-thu-m4) ghi phê duyệt phương pháp kiểm thử chức năng M4 và cách xử lý khác biệt Native/Paseo.

## Verification evidence

- [Kiro V3 sau đăng nhập](reports/M4-functional-verification.md#kiro-v3--xác-minh-sau-đăng-nhập-profile-thử-nghiệm) xác minh nạp qua symlink, thẻ ngắn và đầy đủ, user-scope Management Skill và Paseo generic ACP. CWD nested thiếu catalog skill, dùng Git root với scope service tường minh. Cross-agent regression đã có kết quả từ cả bốn Provider.

- [M4 Closure Report](reports/M4-closure.md) kết luận CONDITIONAL GO và ghi Capability Matrix. Kiro V3 trực tiếp hoàn thành đối chứng và thấy mục fixture trong catalog nhưng còn vướng cách ly nguồn discovery. Antigravity CLI hoàn thành kiểm kê Management Skill tại đích global thứ hai. Cổng M4 → M5 chưa đạt.

- [Shared Workflow M4](reports/M4-functional-verification.md) xác minh task thẻ phát hành qua Codex, Cursor và Antigravity native và qua Paseo 0.18.1. Codex có evidence input skill có cấu trúc và Management Skill user scope. Antigravity CLI có evidence hai đích global. Các gap và lỗi Kiro được ghi theo từng bề mặt.

- [M4 Codex kiểm tra runtime trực tiếp](reports/M4-codex-verification.md#kiểm-tra-runtime-trực-tiếp) đo sandbox helper native của Codex CLI 0.173.0 trên fixture cô lập và chưa xác thực. Đọc marker thành công, tạo file bị từ chối, đối chiếu file vắng trên đĩa. Còn chờ lượt model trong môi trường đủ điều kiện PSS-11.

- [M4 Codex nested discovery và runtime](reports/M4-codex-verification.md#nested-discovery-và-kiểm-thử-runtime) xác minh catalog root/nested/user, marker AGENTS.md và sáu lượt model trên Codex CLI 0.173.0. Phép thử độc lập tái lập lỗi macOS từ chối sandbox lồng nhau trước khi script fixture chạy.

- [M4 Codex verification](reports/M4-codex-verification.md) ghi discovery và đọc tường minh qua App Server của Codex CLI 0.173.0. Profile cô lập ban đầu báo `Not logged in`. [Smoke test theo PSS-11](reports/M4-codex-verification.md#runtime-smoke-test--unblocked) dùng runtime đã đăng nhập qua CLI native trên fixture và xác nhận model invocation. Các phép đo Codex còn mở tiếp tục thuộc M4.

- [M3 Verification](reports/M3-lifecycle-verification.md) xác minh Skills CLI 1.10.0 trên fixture local và well-known cô lập, phát hiện update mở rộng đích và phục hồi lỗi ghi lock. [M3 Closure Report](reports/M3-closure.md) kết luận GO. Mở M4 theo quyền cấp trước tại [PSS-10](decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại) sau khi đối chiếu toàn bộ tiêu chí PASS.

- Bàn giao PSS-10 ngày 2026-12-04 trên `main`, từ `3ec96e3`. Đối chiếu xác nhận của người dùng với hai Closure Report kết luận `GO`. Kiểm tra task đầu tiên của M3 theo roadmap, cổng chuyển M3–M6, quyền Git, M6 Release Gate, 66 liên kết và anchor nội bộ, phạm vi bốn tệp governance và `git diff --check`. Giữ `pss-run.lock` tại Git common directory trên APFS local và xác nhận lệnh `mkdir` cạnh tranh bị từ chối.

- [M2 Closure Report](reports/M2-closure.md) kết luận GO. [Báo cáo mẫu và walkthrough](reports/M2-recommendation-examples.md) ghi ba lượt, nguồn ứng viên, trạng thái tra cứu, dấu vết đọc và kiểm tra bảo toàn nội dung.

- [M1 Closure Report](reports/M1-closure.md) ghi toàn bộ tiêu chí PASS và kết luận GO. M2 được mở theo quyền cấp trước tại [PSS-09](decisions.md#pss-09--quyền-phát-triển-qua-đêm).

- [Bootstrap Closure Report](reports/BOOTSTRAP-closure.md) ghi kiểm tra repository, khóa ghi, bộ tài liệu và điểm bàn giao.
- [M0.1 — Skills CLI](reports/M0.1-skills-cli.md) ghi revision, placement, tracking và giới hạn lifecycle.
- [M0.2 — Find Skills và skills.sh](reports/M0.2-find-skills.md) ghi kiểm tra mã nguồn và HTTP.
- [M0.3–M0.4 — Đặc tả](reports/M0.3-M0.4-specifications.md) đối chiếu chuẩn tài nguyên và điểm vào.
- [M0.5 — Agent Capability Matrix](reports/M0.5-agent-capability-matrix.md) ghi sáu chiều, phiên bản, nguồn và các kiểm tra còn mở.
- [M0.6 — Kiến trúc đề xuất](architecture.md) và [M0.7 — Policy đề xuất](security-model.md).
- [M0 Closure Report](reports/M0-closure.md) kết luận CONDITIONAL GO và ghi điều kiện còn mở.
- Bàn giao governance ngày 2026-12-03 trên `main`. Giữ `pss-run.lock` tại Git common directory trên APFS local, đối chiếu bốn tệp governance với [PSS-09](decisions.md#pss-09--quyền-phát-triển-qua-đêm), task đầu tiên của roadmap và các cổng M1/M2. Kiểm tra đích và anchor của liên kết Markdown nội bộ, phạm vi diff và `git diff --check`. Phiên này chỉ ghi nhận phê duyệt.

## Blockers

- Kiro CLI 3.8.1 V3 đã tháo blocker xác thực trong profile thử nghiệm. Discovery còn giới hạn với CWD nested. Workflow đã xác minh dùng Git root và trỏ tường minh tới AGENTS.md của service.
- Cursor global: dừng phép thử sau khi tool trace ghi nhận glob ngoài fixture. Chưa có evidence Management Skill được nạp từ đích thử. Xác minh giới hạn đọc và liệt kê trước lượt global tiếp theo.
- Lỗi sandbox lồng nhau của Codex đã được lưu làm diagnostic. Đường native dùng binary canonical và đường Paseo với quyền đọc đã hoàn thành workflow mục tiêu theo PSS-13.
- Blocker xác thực Codex đã được tháo bằng đường chạy native trên fixture theo PSS-11.

# Nhật ký quyết định

| Mã | Trạng thái | Quyết định hoặc câu hỏi cần giải quyết |
| --- | --- | --- |
| PSS-01 | Đã xác định | PSS là thiết kế mới, trung lập với stack và độc lập với Paseo Runtime. Paseo Schedules điều phối phát triển. |
| PSS-02 | Đã xác định | Dùng `.agents/` làm nguồn chuẩn cho Skills, Rules, Knowledge và `AGENTS.md` làm điểm vào cấp project. Ưu tiên Native Integration và Progressive Loading. |
| PSS-03 | Cần nghiên cứu | Dùng `manage-project-skills` làm Management Skill và ưu tiên Find Skills cùng Skills CLI. M0.1, M0.2 và M0.6 làm rõ khả năng tái sử dụng, giới hạn và phần còn thiếu. |
| PSS-04 | Cần nghiên cứu | M0.3–M0.6 định hình hợp đồng tài nguyên và ánh xạ theo agent dựa trên tiêu chuẩn và bằng chứng. |
| PSS-05 | Áp dụng cho vận hành repository | Dùng một thư mục khóa tạo nguyên tử tại Git common directory cho các lượt ghi PSS cùng repository. Lượt ngoài phạm vi phối hợp cục bộ cần cơ chế điều phối độc quyền đã được xác minh trước khi ghi. |
| PSS-06 | Đã xác định | Người dùng duyệt từng milestone, có thể cấp trước với điều kiện. Mọi thay đổi tài nguyên chỉ thực hiện khi thuộc phạm vi đã duyệt. Commit, push và release có quyền riêng. M0.7 thiết kế cách biểu diễn và kiểm chứng phê duyệt. |
| PSS-09 | Đã kết thúc | Quyền phát triển qua đêm cho M1–M2. Giữ lịch sử phê duyệt, cổng chuyển M1 và điểm dừng M2. |
| PSS-10 | Đang áp dụng | Người dùng chấp nhận M1–M2, mở M3 và cấp trước quyền có điều kiện cho M4–M6. Dừng tại M6 Release Gate. |
| PSS-11 | Đang áp dụng | Cho phép kiểm thử runtime đã xác thực trên workspace cô lập tại M4 và M6. |
| PSS-14 | Đang áp dụng | Người dùng chấp nhận M4 Closure `CONDITIONAL GO` tại `17c214b` và phê duyệt ngoại lệ chuyển M5. |
| PSS-15 | Đang áp dụng | Chấp nhận UAT-00; UAT-01 GO; UAT-02 Entry READY; v1.0.0 AWAITING FINAL ACCEPTANCE tại thời điểm quyết định. Trạng thái phát hành hiện hành ở PSS-17. |
| PSS-16 | Đã kết thúc (PASS) | ALT-3 Steps 1–4 hoàn tất; G05 RESOLVED; cleanup verified. |
| PSS-17 | Đang áp dụng | A1 APPROVED, A2 Final Acceptance APPROVED WITH CONDITIONS, Release Authorization PENDING. |
| PSS-18 | Đã thay thế một phần bởi PSS-19 | A1/A2 được chấp nhận, PSS dùng MIT License và A3 chỉ được thực hiện preflight. |
| PSS-19 | Đang áp dụng | Chấp nhận Release Candidate, giữ MIT. G23-CRED và G23-GHCACHE chuyển thành OPEN / DEFERRED SECURITY RISKS, không còn chặn phát hành. A3 preflight; release cần quyền riêng. |
| PSS-20 | Đang áp dụng | Release Authorization cho `v1.0.0` được cấp. Phát hành tại `b5b0c70`. Chuẩn bị A4, chưa đổi global. |
| PSS-21 | Đã kết thúc (PASS) | Global Management Skill được cập nhật lên `v1.0.0`, bốn provider PASS. |
| PSS-22 | Đang áp dụng | A5 Final Project Closure. Roadmap đóng, chuyển sang MAINTENANCE_MODE. |
| PSS-23 | Đang áp dụng | Release Authorization `v1.0.1`. Chấp nhận R2.3 CONDITIONAL GO tại ứng viên Skill `7363e23`. |
| PSS-24 | Đang áp dụng | Technology-driven Discovery (T3); mục tiêu ứng viên `v1.0.2`. |
| PSS-25 | Đang áp dụng | Release Authorization `v1.0.2`. Chấp nhận Final Release Review CONDITIONAL GO đã remediate. |

Đối với quyết định kiến trúc phát sinh, ghi ngày, trạng thái, phương án được xem xét, lý do, hệ quả và đường dẫn bằng chứng. Nếu thay thế quyết định cũ, liên kết mục kế nhiệm và giữ lịch sử.

## PSS-07 — Kiến trúc đề xuất sau M0

- **Ngày và trạng thái** — 2026-12-03. Người dùng phê duyệt có điều kiện tại cổng M0. [PSS-09](#pss-09--quyền-phát-triển-qua-đêm)
- **Phương án xem xét** — Đọc nguồn chuẩn trực tiếp, tham chiếu tường minh qua `AGENTS.md`, liên kết từ vị trí native hoặc tạo bản sao riêng cho từng agent. Dùng catalog/CLI upstream cho discovery và lifecycle hoặc xây công cụ riêng.
- **Lý do** — Đọc trực tiếp giảm sao chép nhưng phụ thuộc phạm vi scan của client. Tham chiếu dùng được khi có quyền đọc workspace, với chi phí agent phải đọc thêm theo chỉ dẫn. Liên kết có thể giữ một nguồn chỉnh sửa nhưng phụ thuộc symlink, scope và khả năng di chuyển. Bản sao phát sinh nguy cơ lệch nội dung. CLI đã có lệnh lifecycle và lock, còn ghi đè và phục hồi đòi hỏi kiểm soát bổ sung.
- **Hệ quả** — Dùng `.agents/` làm Single Source of Truth và root `AGENTS.md` làm điểm vào cấp project. Ưu tiên Native Integration và Progressive Loading. Ưu tiên đọc trực tiếp khi có bằng chứng, dùng tham chiếu tường minh làm phương án sẵn có và xét ánh xạ native theo fixture. Chỉ cân nhắc symlink hoặc bản sao riêng theo provider sau khi xác minh. Ưu tiên Find Skills cho discovery và Skills CLI cho lifecycle theo phạm vi milestone. Giữ triển khai tối thiểu, trung lập với framework và tận dụng khả năng upstream.
- **Bằng chứng** — [CLI](reports/M0.1-skills-cli.md), [Find Skills](reports/M0.2-find-skills.md), [Đặc tả](reports/M0.3-M0.4-specifications.md), [Ma trận](reports/M0.5-agent-capability-matrix.md), [Kiến trúc](architecture.md).

## PSS-08 — Phê duyệt thay đổi tài nguyên

- **Ngày và trạng thái** — 2026-12-03. Người dùng phê duyệt tại cổng M0 trong các giới hạn của [PSS-09](#pss-09--quyền-phát-triển-qua-đêm).
- **Phương án xem xét** — Xem xác nhận mặc định của CLI là quyền thực hiện, hoặc yêu cầu chấp thuận phạm vi từ người dùng kèm bằng chứng.
- **Lý do** — Prompt CLI có thể bị bỏ qua và mặc định thay đổi theo phiên bản. Lock lưu nguồn và hash nhưng phạm vi quyền, xung đột và snapshot phục hồi cần chứng cứ riêng.
- **Hệ quả** — Gắn mỗi quyền ghi với đề xuất cụ thể và trạng thái thực tế. Dùng diff, kiểm kê và snapshot cho thao tác có rủi ro ghi đè. Triển khai cưỡng chế theo các milestone phù hợp.
- **Bằng chứng** — [CLI](reports/M0.1-skills-cli.md), [Find Skills](reports/M0.2-find-skills.md), [Policy đề xuất](security-model.md).

## PSS-09 — Quyền phát triển qua đêm

- **Trạng thái** — Quyền lịch sử đã kết thúc tại M2 Closure. [PSS-10](#pss-10--quyền-triển-khai-roadmap-còn-lại) thay thế phạm vi phát triển và quyền Git của mục này.
- **Ngày và nguồn phê duyệt** — 2026-12-03 (Asia/Ho_Chi_Minh). Người dùng cấp quyền trong thông điệp “PSS — Overnight Development Authorization” và chấp nhận kết luận `CONDITIONAL GO` của [M0 Closure Report](reports/M0-closure.md).
- **Phạm vi** — Development Schedule được thực hiện toàn bộ task trong M1 Workspace Foundation và M2 Management Skill Core theo [roadmap](roadmap.md). M1 được mở trước. Quyền mở M2 chỉ có hiệu lực khi toàn bộ acceptance criteria của M1 đạt `PASS`, M1 Closure Report kết luận `GO`, evidence đầy đủ, phạm vi giữ nguyên và không có blocker, security risk hoặc quyết định kiến trúc cần người dùng duyệt. `CONDITIONAL GO` hoặc `NO-GO` tại M1 yêu cầu dừng chờ người dùng. Khi khép M2, chuyển sang `AWAITING_APPROVAL` và dừng trước M3. Mọi quyền trong mục này do người dùng cấp.
- **Quyền Git** — Người dùng cấp riêng quyền commit và push thông thường lên `main` của `anmeo2204/project-skills-system` cho bàn giao governance lần này và các thay đổi đã kiểm tra thuộc M1–M2. Ưu tiên checkpoint hợp lệ và lúc khép milestone. Cấm force push, reset, viết lại lịch sử, merge hoặc xóa branch, release, tạo release tag, thay đổi repository khác và commit secrets, credentials hoặc dữ liệu nhạy cảm. Khi push thất bại hoặc remote có thay đổi ngoài dự kiến, dừng và báo cáo.
- **Giới hạn an toàn** — Áp dụng [mô hình bảo mật](security-model.md) và giữ `pss-run.lock` theo [quy trình](SCHEDULE.md). Chỉ thao tác trong repository PSS và fixture cô lập được phép. Cấm thay đổi môi trường global hay cấu hình Paseo, cài external Skills vào môi trường thật, thực thi untrusted scripts, xây Database, Backend, Dashboard, Orchestrator hoặc Paseo Plugin, và triển khai trước M3–M6.
- **Verification còn mở** — Giữ toàn bộ điều kiện của [M0 Closure Report](reports/M0-closure.md#kết-luận--conditional-go) và [Agent Capability Matrix](reports/M0.5-agent-capability-matrix.md). M3 kiểm tra lifecycle và phục hồi lỗi với CLI cố định. M4 kiểm tra runtime từng bề mặt và qua Paseo, gồm đích global của Antigravity CLI, phạm vi scan của Cursor và symlink ở Kiro. Kết quả catalog có thể thay đổi và audit chỉ dùng làm tín hiệu sàng lọc.
- **Bàn giao** — Phiên ghi nhận quyền chỉ chuẩn bị [STATE.md](STATE.md) cho task đầu tiên của M1. Development Schedule bắt đầu triển khai ở lượt sau.

## PSS-10 — Quyền triển khai roadmap còn lại

- **Ngày và nguồn phê duyệt** — 2026-12-04 (Asia/Ho_Chi_Minh). Người dùng xác nhận đã xem xét và chấp nhận kết quả M1 và M2 trong thông điệp “PSS — Remaining Roadmap Development Authorization”. [M1 Closure Report](reports/M1-closure.md) · [M2 Closure Report](reports/M2-closure.md)
- **Phạm vi** — Development Schedule được thực hiện toàn bộ task thuộc M3 Skill Lifecycle, M4 Multi-Agent Integration, M5 Rules & Knowledge và M6 Pilot & Release Preparation theo [roadmap hiện hành](roadmap.md), đến bước chuẩn bị Release Candidate. M3 là approved scope ban đầu.
- **Quyền chuyển milestone** — Người dùng cấp trước quyền tự chuyển M3 → M4, M4 → M5 và M5 → M6 khi toàn bộ acceptance criteria đạt `PASS`, Closure Report kết luận `GO`, có đầy đủ verification evidence, công việc nằm trong phạm vi đã cấp, và không có blocker, security risk chưa xử lý hoặc quyết định kiến trúc quan trọng chưa được phê duyệt. `CONDITIONAL GO`, `NO-GO` hoặc thiếu bất kỳ điều kiện nào đều yêu cầu dừng chờ người dùng. Giữ nguyên tiêu chí nghiệm thu và chỉ ghi kết quả có bằng chứng. [Development Schedule](SCHEDULE.md#quyền-triển-khai-roadmap-còn-lại)
- **Kiến trúc** — Giữ PSS-07 và PSS-08. Dùng `.agents/` làm Single Source of Truth và `AGENTS.md` làm project-level entry point. Ưu tiên Native Integration, Progressive Loading, upstream Skills CLI và Find Skills. Tái sử dụng mã hiện có và giữ triển khai tối thiểu, trung lập framework. Database, Backend, Dashboard, Orchestrator và Paseo Plugin nằm ngoài phạm vi.
- **M3** — Xác minh Skills CLI, Safe Install, Inventory và Source Tracking, Update Check, Safe Update, Remove, Custom Skill Creation, Restore và Rollback trong fixture, sandbox hoặc môi trường thử nghiệm cô lập. Kiểm tra revision, provenance, checksum, scope, side effects, xử lý xung đột và phục hồi. Cấm cài external Skills vào môi trường thật, thực thi untrusted scripts hoặc sửa hay xóa tài nguyên ngoài fixture.
- **M4** — Xác minh Codex, Cursor, Kiro, Antigravity và Paseo Runtime theo sáu chiều Accessibility, Discovery, Selection, Loading, Execution và Runtime Integration. Ưu tiên fixture và profile cô lập, kể cả khi thử phương án phân phối global. Giữ các verification gaps đã chuyển từ M0, gồm đích global của Antigravity CLI, phạm vi scan của Cursor và symlink ở Kiro. Ghi agent, phiên bản, môi trường, cách kiểm tra và giới hạn. Capability chưa xác minh phải được phản ánh trong kết luận milestone. [M0 Closure Report](reports/M0-closure.md#kết-luận--conditional-go) · [Agent Capability Matrix](reports/M0.5-agent-capability-matrix.md)
- **M5** — Thực hiện Rules Inventory và Initialization, Rules Conflict Detection, Knowledge Inventory và Initialization, Knowledge Freshness Review, AGENTS.md Maintenance và Context Optimization. Bảo toàn nội dung người dùng và tránh tài nguyên trùng lặp.
- **M6** — Thực hiện Clean Project Pilot, Existing Project Pilot bằng fixture hoặc bản sao cô lập được phép, Multi-Stack Compatibility, Multi-Agent Real Task Verification, Token và Context Benchmark, Installation và Uninstallation Verification, Cross-Machine Portability Verification, Documentation và chuẩn bị Release Candidate. Bao phủ [các stack mục tiêu](requirements.md). Dùng môi trường thử nghiệm được cấp quyền. Chỉ ghi xác minh trên máy thứ hai khi đã thực hiện, và phản ánh giới hạn môi trường trong kết luận nghiệm thu.
- **Kiểm soát an toàn** — Duy trì [mô hình bảo mật](security-model.md) và `pss-run.lock`. Chỉ ghi trong repository và fixture thuộc phạm vi được cấp. Cấm thay đổi môi trường hoặc cấu hình global, production projects, production profiles, credentials, authentication hay cấu hình Paseo chính. Cấm vượt quyền sandbox hay security controls, tự cấp thêm quyền hoặc bỏ qua lỗi để tiếp tục roadmap.
- **Quyền Git** — Người dùng cấp riêng quyền commit và push thông thường lên `main` của `anmeo2204/project-skills-system` cho bàn giao governance và mọi thay đổi M3–M6 đã xác minh. Cấm force push, reset hoặc viết lại lịch sử, merge hoặc xóa branch, release hoặc tạo release tag, thay đổi repository khác và commit secrets, credentials hoặc dữ liệu nhạy cảm. Nếu push thất bại hoặc remote có thay đổi ngoài dự kiến, dừng và báo cáo.
- **Bàn giao và điểm dừng** — Phiên phê duyệt chỉ cập nhật governance và đặt [STATE.md](STATE.md) ở `READY` với Skills CLI verification. Khi kết thúc phần M6 được phép, lập M6 Closure Report và Final Project Acceptance Report, tổng hợp evidence, limitations và unresolved risks, chuẩn bị Release Candidate, ghi state `AWAITING_APPROVAL`, commit và push kết quả. Dừng tại M6 Release Gate trước phát hành v1.0.0.

## PSS-11 — Kiểm thử runtime đã xác thực

- **Nguồn phê duyệt** — Người dùng cấp quyền ngày 2026-12-04 (Asia/Ho_Chi_Minh) trong thông điệp “PSS — M4 Runtime Verification Unblock”.
- **Phạm vi** — Tại M4 và M6, cho phép phiên thử riêng trên fixture cô lập qua cơ chế chính thức của Codex, Cursor, Kiro, Antigravity và Paseo. Phiên có thể dùng xác thực đã có trong runtime và gọi model hoặc truy cập mạng ở mức bài kiểm thử yêu cầu. Ưu tiên native runtime hoặc phiên Paseo trên fixture. Cô lập profile vẫn áp dụng khi thử phân phối, cài đặt hoặc gỡ bỏ có thể ảnh hưởng profile đang dùng.
- **Giới hạn** — Áp dụng [kiểm soát runtime](security-model.md#kiểm-tra-runtime-đã-xác-thực-tại-m4-và-m6) và [Development Schedule](SCHEDULE.md#kiểm-thử-runtime-tại-m4-và-m6). Quyền này bổ sung ngoại lệ có phạm vi cho việc dùng xác thực sẵn có và để runtime tự ghi trạng thái thông thường. Giữ nguyên thẩm quyền Git, điều kiện tự chuyển milestone theo PSS-10, tiêu chí nghiệm thu, toàn bộ verification gaps và điểm dừng M6 Release Gate.

## PSS-12 — Direct Agent Development

- **Nguồn phê duyệt** — Ngày 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp “PSS — Direct Development Continuation”. Xác minh Paseo 0.12.0 báo `PSS - Development Runner` ở trạng thái `paused`. Checkout sạch, `HEAD`, `origin/main` và GitHub `refs/heads/main` cùng ở `83cd83f` khi bàn giao.
- **Vận hành** — Phiên trực tiếp tiếp tục từ M4 Codex Integration theo [STATE.md](STATE.md), giữ evidence M0–M4 đã xác minh. Checkpoint theo tiến độ công việc, độc lập với lịch và giới hạn thời gian của lượt Schedule. Dùng [quy trình hiện hành](SCHEDULE.md) cho khóa ghi, evidence và cổng nghiệm thu.
- **Phạm vi và quyền** — Giữ PSS-10 và PSS-11 cho M4–M6, mô hình bảo mật, khóa `pss-run.lock` và quyền commit/push thông thường lên `main`. Tiếp tục qua các task đủ điều kiện. M6 Release Gate giữ `AWAITING_APPROVAL` và phát hành v1.0.0 cần quyền riêng.

## PSS-13 — Phương pháp nghiệm thu M4

- **Nguồn phê duyệt** — Người dùng duyệt cả ba quyết định trong [M4 Verification Scope Review](reports/M4-verification-scope-review.md) qua thông điệp “PSS — M4 Verification Scope Approval”. Baseline triển khai `c1be7d6`.
- **Phương pháp** — Dùng Functional Workflow Tests để đo Execution. Runtime Diagnostic Tests hỗ trợ phân loại lỗi khi cần. Ưu tiên Paseo khi đã xác minh quyền native hiệu lực. Dùng phiên native trực tiếp để thu evidence chức năng khi Paseo chưa đủ điều kiện. Ghi kết quả Native Runtime Compatibility và Paseo Runtime Compatibility riêng.
- **Phạm vi** — Dựng fixture và ca thử dùng chung, tái sử dụng evidence hợp lệ. Kiro symlink là phương án thử trong fixture. Giữ PSS-10, PSS-11, PSS-12, mô hình bảo mật, khóa ghi, thẩm quyền Git, cổng nghiệm thu và M6 Release Gate. Phê duyệt này áp dụng cho việc triển khai phương pháp kiểm thử M4.

## PSS-14 — Chấp nhận M4 CONDITIONAL GO và ngoại lệ mở M5

- **Nguồn phê duyệt** — Ngày 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp “PSS — M4 Acceptance & Remaining Roadmap”. Baseline chấp nhận [M4 Closure Report](reports/M4-closure.md) tại commit `17c214b`.
- **Phạm vi chấp nhận** — Chấp nhận kết quả Functional Workflow của cả bốn Provider qua Native Runtime và Paseo trong phạm vi đã xác minh. Giữ nguyên toàn bộ evidence, Capability Matrix và các trạng thái `PARTIAL`/`BLOCKED`. Không đánh dấu `PASS` cho tiêu chí chưa xác minh. Không xây Adapter, Wrapper hoặc nhân bản Skill chỉ để đạt `PASS`.
- **Ngoại lệ cổng M4 → M5** — Người dùng phê duyệt ngoại lệ chuyển sang M5 theo [PSS-10](#pss-10--quyền-triển-khai-roadmap-còn-lại) dù Closure kết luận `CONDITIONAL GO`. Ngoại lệ chỉ mở M5; các điều kiện tự chuyển M5 → M6 và điểm dừng M6 Release Gate của PSS-10 vẫn giữ nguyên.
- **Compatibility backlog** — Phân loại tại [Compatibility Backlog](reports/compatibility-backlog.md). Required Verification Before Release thuộc M6. Deferred Compatibility Improvements không chặn M5.
- **Giới hạn** — Giữ Security Policy, PSS-10 đến PSS-13 và concurrency protection. Không thực hiện lại M0–M4. Không phát hành v1.0.0 khi chưa có phê duyệt riêng.

## PSS-15 — Chấp nhận UAT-00 và ủy quyền UAT-01

- **Nguồn phê duyệt** — Ngày 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp “PSS — UAT-00 Acceptance & UAT-01 Authorization”. Baseline review [UAT-00](reports/UAT-00-cross-milestone-audit.md) tại commit `898dcde`.
- **Chấp nhận** — Chấp nhận Cross-Milestone Audit, Requirements Traceability Matrix và Release Gap Register. Giữ nguyên lịch sử và kết luận Audit ban đầu (kể cả **NOT READY cho UAT-01** theo điều kiện Required Before Release lúc audit).
- **Phân biệt cổng** — **UAT Entry Gate: READY.** **v1.0.0 Release Gate: NOT READY.** G05 và G06 vẫn là Required Before Release và chưa được miễn.
- **UAT-01** — Cho phép bắt đầu UAT-01 và xử lý G05/G06 trong UAT-01 thay vì bắt buộc hoàn thành trước Entry Gate. Ưu tiên tài liệu chính thức, cơ chế native, profile cô lập đã xác thực. Tách Native Discovery bắt buộc khỏi Desktop/Interactive Picker (G10). Không Adapter/Wrapper/nhân bản Skill. Không hạ Security Policy để đạt PASS.
- **Giới hạn** — Giữ kiến trúc PSS, Security Policy, concurrency protection. Không mở rộng tính năng mới. Không đổi global environment hoặc project thật khi chưa được duyệt. Không phát hành v1.0.0. Dừng sau UAT-01 để người dùng review.

## PSS-16 — G05 ALT-3 controlled user-scope verification

- **Nguồn phê duyệt** — Ngày 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp “PSS — G05 ALT-3 Controlled Global Skill Verification”. Chấp nhận [auth analysis](reports/UAT-01-g05-auth-analysis.md); chọn ALT-3; không ALT-1/ALT-2.
- **Phạm vi** — Cho phép controlled verification tại `~/.cursor/skills/` với Cursor Native Authenticated Runtime hiện tại. Không đổi authentication, credentials, Keychain, production settings hoặc Paseo config. Không logout/login lại. Không xóa Keychain item.
- **Cổng từng bước** — Step 1 preflight + exact change plan → dừng phê duyệt trước khi ghi. Step 2 verification chỉ sau duyệt plan. Step 3 cleanup chỉ sau duyệt danh sách gỡ. Step 4 UAT-01 final quality sau cleanup.
- **Giới hạn ghi** — Không ghi đè skill hiện có. Không tạo project-local cùng tên. Chỉ gỡ tài nguyên do lượt thử tạo. Không Adapter/Wrapper. Không tự miễn Acceptance Criteria. Không phát hành v1.0.0.
- **Kết thúc** — 2026-12-04: Step 2 PASS, Step 3 Cleanup PASS, Step 4 Final Quality PASS. G05 **RESOLVED**. Xem [UAT-01 Closure](reports/UAT-01-closure.md).

## PSS-17 — A2 Final Acceptance

- **Nguồn phê duyệt** — 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp người dùng “PSS — A2 Final Acceptance & Release Candidate Preparation”. A1 **APPROVED** tại `a53795428ea191981ebae7a5bb3ddfc53d3cbd2a`. A2 Final Acceptance **APPROVED WITH CONDITIONS**.
- **Nghiệm thu kỹ thuật** — Technical Acceptance **CONDITIONAL GO**. M0–M6 và các UAT áp dụng **COMPLETED**, L1–L9 **ACCEPTED**, G21 **CLOSED**. G23-HIST **RESOLVED** trong reachable Git history. Quyết định giữ nguyên lịch sử sau UAT-05C và các kết luận đã chấp nhận.
- **Điều kiện phát hành** — G23-CRED là **Mandatory Release Gate** và cần bằng chứng xác minh độc lập rằng credential đã lộ không còn hợp lệ. G23-GHCACHE **OPEN** và cần xác minh purge hoặc quyết định riêng của người dùng chấp nhận rủi ro tồn dư trước release. Quyết định chấp nhận rủi ro G23-GHCACHE vẫn đang chờ.
- **Quyền và điểm dừng tại A2** — Release Authorization **PENDING**. A2 được cập nhật tài liệu và kiểm tra Release Candidate cục bộ, với quyền commit/push được cấp riêng sau review. Trạng thái sau bàn giao A2 ở [PSS-18](#pss-18--a3-release-preflight). [Báo cáo A2](reports/A2-final-acceptance-release-candidate-readiness.md)

## PSS-18 — A3 Release Preflight

- **Nguồn phê duyệt** — 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp người dùng “PSS — A3 Release Preflight”. A1 và A2 được chấp nhận. Commit A2 đã push lên `main` tại `4ee65f356b813896bd01b41c520e491099705c29` và được giữ nguyên. Final Acceptance giữ **APPROVED WITH CONDITIONS**.
- **Giấy phép PSS** — Người dùng chọn MIT và xác nhận `Copyright (c) 2026 An Duong` cùng quyền cấp phép PSS theo MIT. Giữ giấy phép và thông báo hiện có của bên thứ ba. [LICENSE](../LICENSE) · [License and Portability Audit](reports/license-portability-audit.md)
- **Phạm vi và điều kiện phát hành** — Giữ M0–M6, UAT và L1–L9 đã chấp nhận. Phần liên quan golang-core giới hạn ở đối chiếu bằng chứng đã sanitize cho G23-CRED. Các cải tiến bảo mật khác của golang-core nằm ngoài điều kiện phát hành PSS. G23-CRED vẫn cần xác minh độc lập và G23-GHCACHE vẫn cần purge đã xác minh hoặc quyết định riêng chấp nhận rủi ro.
- **Điểm dừng** — A3 chỉ được làm preflight. Commit, push, tag và publish cần phê duyệt riêng. Release Authorization **PENDING**. [Kết quả preflight](reports/FINAL-acceptance.md#a3-release-preflight)

## PSS-19 — Final Release Decision và chuyển Security Risks sang Deferred

- **Nguồn phê duyệt** — 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp người dùng “PSS — Final Release & Project Closure”. Baseline `7481066ab4f222f0505632e3c5fb8e73726c7a7a`.
- **Quyết định** — Chấp nhận Release Candidate hiện tại. Giữ MIT License. Không phát triển thêm tính năng. Giữ nguyên L1–L9 và mọi kết quả nghiệm thu trước đây. Không truy cập, kiểm tra hay sửa golang-core.
- **Thay thế điều kiện phát hành** — Điều kiện của [PSS-17](#pss-17--a2-final-acceptance) và [PSS-18](#pss-18--a3-release-preflight) về G23-CRED (Mandatory Release Gate) và G23-GHCACHE (xác minh purge hoặc chấp nhận rủi ro) được thay bằng quyết định này. Hai mục không còn là cổng phát hành.
- **Trạng thái rủi ro** — **G23-CRED** và **G23-GHCACHE** ghi nhận là **OPEN / DEFERRED SECURITY RISKS**. Không tuyên bố đã khắc phục hay xác minh. Credential seed dev của pilot chưa được xác minh là đã vô hiệu. Commit cũ có thể còn truy cập qua SHA trực tiếp trên GitHub, và bản sao bên thứ ba có thể tồn tại.
- **Hệ quả** — Người dùng chủ động chấp nhận phát hành khi hai rủi ro còn mở. Việc xử lý thuộc người dùng và chủ pilot, ngoài phạm vi phát hành PSS.
- **Phạm vi A3** — Chỉ preflight. Commit, push, tag và publish `v1.0.0` cần quyền riêng. A4 (cập nhật Global Management Skill) và A5 (đóng dự án) chỉ bắt đầu sau khi A3 được duyệt và phát hành.

## PSS-20 — Release Authorization v1.0.0 và chuyển sang A4

- **Nguồn phê duyệt** — 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp người dùng “PSS — A3 Official Release v1.0.0”. Chấp nhận commit `b5b0c7013783a7528e2e1749dad4317da9c68e59` và toàn bộ [PSS-19](#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred). A3 Release Preflight được phê duyệt.
- **Quyền cấp** — Commit, push thông thường, tạo annotated tag và publish GitHub Release `v1.0.0` trong phạm vi A3. Không xử lý golang-core. Deferred security risks và accepted limitations giữ nguyên.
- **Ghi nhận thực thi** — Trước thông điệp này, theo đề xuất A3 đã được người dùng chấp thuận (“Theo đề xuất của mày nhé”), commit `b5b0c70` đã push, tag `v1.0.0` đã tạo và release đã publish. Tag trỏ đúng baseline được phê duyệt. Lượt này xác minh lại và không tạo lại hay đổi tag.
- **Kết quả** — Release [PSS v1.0.0](https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.0). Chi tiết ở [A3 Release Preflight](reports/FINAL-acceptance.md#a3-release-preflight).
- **A4** — Chuẩn bị xong, chưa thay đổi global filesystem. [Kế hoạch A4](reports/A4-global-management-skill-update-plan.md). Cập nhật cần phê duyệt riêng.

## PSS-21 — A4 Global Management Skill Update

- **Nguồn phê duyệt** — 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp người dùng “Theo đề xuất và push nhé” trả lời [kế hoạch A4](reports/A4-global-management-skill-update-plan.md).
- **Phạm vi được duyệt** — Ghi hai tệp trong `~/.agents/skills/manage-project-skills/`, tạo `~/.pss-a4-backup/`, cập nhật bằng stage và `mv`, chạy bốn phiên native discovery chỉ đọc, rollback nếu kiểm nội dung hoặc phạm vi thất bại, và push kết quả. Không đổi skill khác, cấu hình provider hay Paseo.
- **Kết quả** — PASS, không rollback. [Báo cáo A4](reports/A4-global-management-skill-update.md).

## PSS-22 — A5 Final Project Closure

- **Nguồn phê duyệt** — 2026-12-04 (Asia/Ho_Chi_Minh), thông điệp người dùng “PSS — A5 Final Project Closure”. Người dùng chấp nhận A3 và A4 tại `4e3ae062d491e6226a715db07e9eade3c3dc3a17`, duyệt tài liệu A5 và cấp quyền commit/push thường lên `main`.
- **Kết thúc phát triển** — M0–M6, các UAT áp dụng và A1–A5 đóng. [STATE](STATE.md) chuyển sang `MAINTENANCE_MODE`, kết thúc các lượt phát triển tự động. Các lượt bảo trì cần phạm vi rõ ràng do người dùng duyệt. [Maintenance Policy](maintenance.md)
- **Kế thừa nghiệm thu** — Giữ L1–L9, G21 CLOSED, G23-HIST RESOLVED trong reachable Git history, và G23-CRED/G23-GHCACHE OPEN / DEFERRED SECURITY RISKS theo PSS-19. Giữ tag và release `v1.0.0`, bản global theo A4 và backup A4. [Final Closure Report](reports/A5-final-closure.md)

## PSS-23 — Release Authorization v1.0.1

- **Nguồn phê duyệt** — 2026-12-05 (Asia/Ho_Chi_Minh), thông điệp người dùng “PSS Core — v1.0.1 Release Authorization and Closure”. Chấp nhận R2.3 **CONDITIONAL GO** và giới hạn provider đã ghi. Ứng viên nội dung Skill: `7363e23104e549bf974fea9cd5e779a92682761a`. Commit nghiệm thu runtime cuối: `f480cefe077779b837996d4a14c667e7343af305`.
- **Quyền cấp** — Cập nhật tài liệu phát hành, commit/push thường lên `main`, tạo annotated tag và publish GitHub Release `v1.0.1`. Không force-push. Không đổi kiến trúc, không sửa thêm Management Skill, không cập nhật Global production Skill, không đổi Paseo PSS Manager, không đổi project thật hay cấu hình provider.
- **Phạm vi nội dung** — Ba tệp Skill tại ứng viên phải khớp bản phát hành. Tài liệu mô tả Comprehensive Capability Assessment, gap-driven recommendations, executable vs procedural guidance, canonical source protection, explicit approval gate, progressive loading, runtime Codex/Cursor/Kiro/Antigravity và giới hạn native discovery còn lại.
- **Kết quả** — Xem [Release notes v1.0.1](release-notes-v1.0.1.md) và [Closure](reports/R-release-v1.0.1-closure.md).

## PSS-24 — Technology-driven Discovery (T3)

- **Nguồn phê duyệt** — 2026-12-06 (Asia/Ho_Chi_Minh), thông điệp người dùng “T3 — Technology-driven Discovery Implementation”. Baseline PSS Core `v1.0.1`; mục tiêu ứng viên `v1.0.2`.
- **Quyền cấp** — Cập nhật Management Skill canonical trong repository, references, tài liệu và regression liên quan; commit/push thường lên `main`. Không sửa Global Management Skill đang dùng, PSS Manager, VBI/Viefone hay project thật. Không thêm Engine/Database/Provider Adapter/Catalog riêng. Không tạo tag hoặc release `v1.0.2` trong T3. Dừng sau báo cáo T3 để chờ review trước T4.
- **Quyết định kiến trúc (T-D1–T-D10)** —
  - **T-D1** — Kết hợp Gap-driven Recommendation và Technology-driven Discovery trong cùng Management Skill.
  - **T-D2** — Tích hợp trực tiếp vào Manage Project Skills; không tách skill hay workflow riêng.
  - **T-D3** — Nhận diện stack và phiên bản thực tế từ manifest, lockfile và cấu hình project.
  - **T-D4** — Ưu tiên Official Skills, skills.sh và Skills CLI đã đánh giá.
  - **T-D5** — Kiểm tra compatibility theo version, architecture, tooling và agent trước khi đề xuất.
  - **T-D6** — Chỉ đề xuất ứng viên có giá trị bổ sung thực tế so với Skills, Rules và Knowledge hiện có.
  - **T-D7** — Giới hạn phạm vi tìm kiếm và context; dừng khi đủ bằng chứng quyết định.
  - **T-D8** — Giữ Explicit User Approval trước mọi tạo/cài/cập nhật/gỡ/ánh xạ.
  - **T-D9** — Không bổ sung Engine, Database, Provider Adapter hoặc Catalog riêng.
  - **T-D10** — Giữ nguyên giao diện và workflow của PSS Manager.
- **Hệ quả** — Kết luận bao phủ “Đủ” không tự động bỏ qua khảo sát công nghệ chính khi chưa có bằng chứng khảo sát phù hợp. Maintenance ưu tiên công nghệ mới, đổi phiên bản, nhu cầu mới hoặc ứng viên cần đánh giá lại; không giả định đã khảo sát khi thiếu bằng chứng. [Management Skill](../.agents/skills/manage-project-skills/SKILL.md) · [Báo cáo T3](reports/T3-technology-driven-discovery.md)
- **Gắn phiên bản phát hành** — Dù Technology-driven Discovery là mở rộng hành vi tương thích (policy có thể ánh xạ MINOR), ứng viên vẫn phát hành dưới **`v1.0.2` (PATCH)** theo mục tiêu đã chốt ở PSS-24: không đổi inventory gói Skill (3 tệp), không phá hợp đồng Core/Manager, và T4.2/T4.3 chủ yếu củng cố cổng phê duyệt đã có. Chi tiết và hướng dẫn nâng cấp: [Release notes v1.0.2](release-notes-v1.0.2.md).

## PSS-25 — Release Authorization v1.0.2

- **Nguồn phê duyệt** — 2026-12-06 (Asia/Ho_Chi_Minh), thông điệp người dùng “Duyệt và làm tiếp bước tiếp theo nhé” sau remediation CONDITIONAL GO. Chấp nhận Final Release Review **CONDITIONAL GO** đã được remediate; ứng viên Skill `7ef400ed2676570023334389b2a3a05b98c83045`; evidence continuity `81985eb6eef24318d74f8440eb726866757ad542`.
- **Quyền cấp** — Cập nhật tài liệu phát hành, commit/push thường lên `main`, tạo annotated tag và publish GitHub Release `v1.0.2`. Không force-push. Không đổi kiến trúc, không sửa thêm Management Skill bytes, không cập nhật Global production Skill, không đổi Paseo PSS Manager, không đổi project thật hay cấu hình provider trong lượt này.
- **Phạm vi nội dung** — Ba tệp Skill tại ứng viên phải khớp bản phát hành. Tài liệu mô tả Technology-driven Discovery, later-turn Explicit Approval Gate, Soft Policy limits, PATCH rationale và upgrade từ `v1.0.1`.
- **Kết quả** — Xem [Release notes v1.0.2](release-notes-v1.0.2.md) và [Closure](reports/R-release-v1.0.2-closure.md).

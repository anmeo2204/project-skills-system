# Nhật ký quyết định

| Mã | Trạng thái | Quyết định hoặc câu hỏi cần giải quyết |
| --- | --- | --- |
| PSS-01 | Đã xác định | PSS là thiết kế mới, trung lập với stack và độc lập với Paseo Runtime. Paseo Schedules điều phối phát triển. |
| PSS-02 | Đã xác định | Dùng `.agents/` làm nguồn chuẩn cho Skills, Rules, Knowledge và `AGENTS.md` làm điểm vào cấp project. Ưu tiên Native Integration và Progressive Loading. |
| PSS-03 | Cần nghiên cứu | Dùng `manage-project-skills` làm Management Skill và ưu tiên Find Skills cùng Skills CLI. M0.1, M0.2 và M0.6 làm rõ khả năng tái sử dụng, giới hạn và phần còn thiếu. |
| PSS-04 | Cần nghiên cứu | M0.3–M0.6 định hình hợp đồng tài nguyên và ánh xạ theo agent dựa trên tiêu chuẩn và bằng chứng. |
| PSS-05 | Áp dụng cho vận hành repository | Dùng một thư mục khóa tạo nguyên tử tại Git common directory cho các lượt ghi PSS cùng repository. Lượt ngoài phạm vi phối hợp cục bộ cần cơ chế điều phối độc quyền đã được xác minh trước khi ghi. |
| PSS-06 | Đã xác định | Người dùng duyệt từng milestone. Mọi thay đổi tài nguyên chỉ thực hiện khi thuộc phạm vi đã duyệt. Commit, push và release có quyền riêng. M0.7 thiết kế cách biểu diễn và kiểm chứng phê duyệt. |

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

- **Ngày và nguồn phê duyệt** — 2026-12-03 (Asia/Ho_Chi_Minh). Người dùng cấp quyền trong thông điệp “PSS — Overnight Development Authorization” và chấp nhận kết luận `CONDITIONAL GO` của [M0 Closure Report](reports/M0-closure.md).
- **Phạm vi** — Development Schedule được thực hiện toàn bộ task trong M1 Workspace Foundation và M2 Management Skill Core theo [roadmap](roadmap.md). M1 được mở trước. Quyền mở M2 chỉ có hiệu lực khi toàn bộ acceptance criteria của M1 đạt `PASS`, M1 Closure Report kết luận `GO`, evidence đầy đủ, phạm vi giữ nguyên và không có blocker, security risk hoặc quyết định kiến trúc cần người dùng duyệt. `CONDITIONAL GO` hoặc `NO-GO` tại M1 yêu cầu dừng chờ người dùng. Khi khép M2, chuyển sang `AWAITING_APPROVAL` và dừng trước M3. Mọi quyền trong mục này do người dùng cấp.
- **Quyền Git** — Người dùng cấp riêng quyền commit và push thông thường lên `main` của `anmeo2204/project-skills-system` cho bàn giao governance lần này và các thay đổi đã kiểm tra thuộc M1–M2. Ưu tiên checkpoint hợp lệ và lúc khép milestone. Cấm force push, reset, viết lại lịch sử, merge hoặc xóa branch, release, tạo release tag, thay đổi repository khác và commit secrets, credentials hoặc dữ liệu nhạy cảm. Khi push thất bại hoặc remote có thay đổi ngoài dự kiến, dừng và báo cáo.
- **Giới hạn an toàn** — Áp dụng [mô hình bảo mật](security-model.md) và giữ `pss-run.lock` theo [quy trình](SCHEDULE.md). Chỉ thao tác trong repository PSS và fixture cô lập được phép. Cấm thay đổi môi trường global hay cấu hình Paseo, cài external Skills vào môi trường thật, thực thi untrusted scripts, xây Database, Backend, Dashboard, Orchestrator hoặc Paseo Plugin, và triển khai trước M3–M6.
- **Verification còn mở** — Giữ toàn bộ điều kiện của [M0 Closure Report](reports/M0-closure.md#kết-luận--conditional-go) và [Agent Capability Matrix](reports/M0.5-agent-capability-matrix.md). M3 kiểm tra lifecycle và phục hồi lỗi với CLI cố định. M4 kiểm tra runtime từng bề mặt và qua Paseo, gồm đích global của Antigravity CLI, phạm vi scan của Cursor và symlink ở Kiro. Kết quả catalog có thể thay đổi và audit chỉ dùng làm tín hiệu sàng lọc.
- **Bàn giao** — Phiên ghi nhận quyền chỉ chuẩn bị [STATE.md](STATE.md) cho task đầu tiên của M1. Development Schedule bắt đầu triển khai ở lượt sau.

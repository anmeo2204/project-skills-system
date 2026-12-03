# M0 Closure Report — Research & Architecture

- **Phạm vi** — M0.1–M0.7. Nghiên cứu nguồn, kiểm tra đọc-only và thiết kế trên checkout `project-skills-system`, branch `main`, ngày 2026-12-03 (Asia/Ho_Chi_Minh). Base `aaa936daa2ebaf8c3a10a76e7ff913108af9b845`.
- **Mục tiêu** — Quyết định khả năng tái sử dụng Skills CLI và Find Skills, xác định ranh giới tích hợp agent, đề xuất cách tổ chức và phê duyệt thay đổi tài nguyên.

## Tasks, deliverables và nghiệm thu

| Task | Deliverable | Kết quả đối chiếu |
| --- | --- | --- |
| M0.1 | [Skills CLI](M0.1-skills-cli.md) | Ghi release, commit, cách lấy nguồn, entry point, đích ghi, lock và các giới hạn restore. Kiểm tra tĩnh dựa trên mã và test upstream. |
| M0.2 | [Find Skills và skills.sh](M0.2-find-skills.md) | Đối chiếu hướng dẫn, API và telemetry. Quan sát một truy vấn có ứng viên, một truy vấn rỗng, một bộ lọc owner và HTTP 401 trên API v1 không xác thực. |
| M0.3–M0.4 | [Đặc tả Agent Skills và AGENTS.md](M0.3-M0.4-specifications.md) | Ghi nguồn cố định, yêu cầu định dạng, nạp theo nhu cầu và giới hạn của convention. |
| M0.5 | [Agent Capability Matrix](M0.5-agent-capability-matrix.md) | Bao phủ bốn agent và sáu chiều cho Skills và cho nhóm AGENTS.md/Rules/Knowledge. Có phiên bản local, bằng chứng theo bề mặt, giả thuyết và fixture tái kiểm. |
| M0.6 | [Kiến trúc đề xuất](../architecture.md) · [PSS-07](../decisions.md#pss-07--kiến-trúc-đề-xuất-sau-m0) | Chọn điểm vào, nguồn chuẩn, phương án truy cập, luồng Management Skill và dữ liệu theo dõi tối thiểu. So sánh đọc trực tiếp, tham chiếu, liên kết và bản sao. |
| M0.7 | [Policy đề xuất](../security-model.md) · [PSS-08](../decisions.md#pss-08--phê-duyệt-thay-đổi-tài-nguyên) | Định nghĩa provenance, bằng chứng phê duyệt, kiểm lại scope, fixture cô lập, giới hạn quyền, cập nhật, gỡ và phục hồi. |

## Kiểm tra bàn giao

- Đầu lượt dùng `git rev-parse`, `git worktree list --porcelain` và `git status --short --branch` để xác nhận worktree `main` sạch, cùng Git common directory local trên APFS. Giữ khóa `pss-run.lock` trong toàn bộ lượt ghi.
- Đối chiếu đường dẫn evidence trong state, file nguồn CLI tại commit đã tải, liên kết Markdown nội bộ và các mục nghiệm thu. Đã xác minh 9 tệp đúng phạm vi, 37 liên kết nội bộ, đường dẫn mã nguồn theo revision và hai bảng capability. `git diff --check` và kiểm tra whitespace trên báo cáo mới đều đạt. Môi trường CLI và kết quả HTTP nằm trong các báo cáo tương ứng.

## Kết luận — CONDITIONAL GO

Có đủ bằng chứng để đề xuất M1 xác lập workspace contract, khởi tạo và kiểm tra idempotency sau khi người dùng phê duyệt. M1 cần bảo toàn nội dung hiện có và dùng điểm vào tường minh. Mọi giả định về discovery hoặc ánh xạ native cần kiểm chứng trước khi trở thành yêu cầu bắt buộc của workspace.

Các điều kiện còn mở gồm thử lifecycle và phục hồi lỗi với CLI cố định ở M3, đo runtime từng bề mặt và qua Paseo ở M4. Điểm cần kiểm tra riêng là đích global của Antigravity CLI, phạm vi scan của Cursor và symlink ở Kiro. Dữ liệu catalog có thể thay đổi và kết quả audit chỉ hỗ trợ sàng lọc. Lượt M0 chưa chạy cài đặt skill hoặc thử task trong phiên native.

**Next action** — Người dùng xem xét kết luận M0 và quyết định có phê duyệt M1 hay không.

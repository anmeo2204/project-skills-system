# Roadmap PSS

**Đã đóng tại A5.** M0–M6, các UAT áp dụng và A1–A5 đã hoàn tất. Giữ nguyên kết luận nghiệm thu của từng giai đoạn. Từ đây công việc được tiếp nhận theo [Maintenance Policy](maintenance.md). [Final Closure Report](reports/A5-final-closure.md)

Mỗi milestone kết thúc bằng Closure Report theo [quy trình Development Schedule](SCHEDULE.md). Các mục evidence dưới đây mô tả bằng chứng cần thu thập. Kết luận GO, CONDITIONAL GO hoặc NO-GO chỉ được gán khi đối chiếu kết quả với tiêu chí nghiệm thu. [STATE.md](STATE.md) ghi phạm vi hiện hành.

## M0 — Research & Architecture

- **Mục tiêu và phạm vi** — Xác định phương án kiến trúc và bảo mật có căn cứ qua nghiên cứu nguồn và xác minh có kiểm soát.
- **Tasks** — M0.1 Skills CLI source code và capabilities. M0.2 Find Skills và skills.sh. M0.3 Agent Skills Specification. M0.4 AGENTS.md Specification. M0.5 Agent Capability Matrix. M0.6 Architecture Design. M0.7 Security Model và Approval Policy.
- **Deliverables và nghiệm thu** — Báo cáo nguồn, ma trận bốn agent theo sáu chiều, kiến trúc đề xuất và policy phê duyệt. Mỗi kết luận quan trọng có nguồn hoặc kết quả tái lập, và giả thuyết chưa kiểm chứng có trạng thái rõ ràng.
- **Evidence** — Phiên bản hoặc revision, đường dẫn nguồn, ngày truy cập, môi trường, lệnh hoặc thao tác kiểm tra và kết quả.
- **Rủi ro và giới hạn** — Tài liệu có thể lệch hành vi theo phiên bản và môi trường. Giới hạn nghiên cứu và thử nghiệm theo quyền được cấp.

## M1 — Workspace Foundation

- **Mục tiêu và phạm vi** — Xác lập workspace contract và thao tác khởi tạo, kiểm tra workspace.
- **Tasks** — Workspace Contract, AGENTS.md Template, Skills/Rules/Knowledge Contracts, Initialize và Inspect Workspace, bảo toàn nội dung, xác minh idempotency.
- **Deliverables và nghiệm thu** — Hợp đồng tài nguyên, mẫu entry point và quy trình hoặc công cụ khởi tạo, kiểm tra. Chạy trên project trống và project có sẵn. Chạy lại phải giữ nguyên nội dung, kể cả khi lần đầu phát hiện một phần cấu trúc đã tồn tại.
- **Evidence** — Kết quả kiểm kê và so sánh nội dung trước, sau và sau lần chạy lặp.
- **Rủi ro và giới hạn** — Tệp trùng tên, quyền ghi và cấu trúc đặc thù có thể cản trở khởi tạo.

## M2 — Management Skill Core

- **Mục tiêu và phạm vi** — Xây dựng luồng đề xuất Skills theo nhu cầu project.
- **Tasks** — Management Skill entry point, Project Analysis, Existing Skills Inventory, Skill Gap Analysis, Find Skills Integration, Skill Evaluation, Recommendation Report, Progressive Loading.
- **Deliverables và nghiệm thu** — Management Skill và báo cáo đề xuất mẫu có thể truy về khoảng trống, nguồn và đánh giá. Chứng minh luồng xử lý cả trường hợp có và không có ứng viên phù hợp, và chỉ nạp tài liệu chi tiết khi cần.
- **Evidence** — Các lượt chạy mẫu, kiểm kê, nguồn ứng viên, quyết định đề xuất và dấu vết nạp ngữ cảnh.
- **Rủi ro và giới hạn** — Kết quả tìm kiếm biến động và có thể chứa hướng dẫn không đáng tin. Thay đổi lifecycle thuộc M3.

## M3 — Skill Lifecycle

- **Mục tiêu và phạm vi** — Quản lý thay đổi Skills đã duyệt và phục hồi được.
- **Tasks** — Skills CLI verification, Safe Install, Inventory và Source Tracking, Update Check, Safe Update, Remove, Custom Skill Creation, Restore và Rollback.
- **Deliverables và nghiệm thu** — Quy trình lifecycle theo phạm vi được duyệt, lưu được nguồn và phiên bản. Chứng minh phục hồi nội dung có trước khi một thao tác dở dang hoặc bị hủy. Bảo toàn tài nguyên ngoài phạm vi.
- **Evidence** — Kiểm kê và diff trước, sau, cùng một kịch bản lỗi và kết quả phục hồi.
- **Rủi ro và giới hạn** — Side effects của CLI, nguồn đã đổi và xung đột giữa tài nguyên local với bản cài đặt.

## M4 — Multi-Agent Integration

- **Mục tiêu và phạm vi** — Xác minh tương tác thực tế trên Codex, Cursor, Kiro, Antigravity và khi được Paseo điều phối.
- **Tasks** — Tích hợp từng agent, Global Management Skill Distribution, Native Discovery Verification, Progressive Loading Verification, Cross-Agent Regression, Paseo Runtime Verification.
- **Deliverables và nghiệm thu** — Hướng dẫn và báo cáo tái lập cho từng agent. Đánh giá riêng sáu chiều, gồm kiểm tra khả năng sử dụng workspace độc lập và hành vi khi Paseo điều phối. Ghi rõ phiên bản và giới hạn của từng phương án phân phối.
- **Evidence** — Phiên bản, cấu hình tối thiểu, thao tác, dấu vết nạp và kết quả task trên từng môi trường.
- **Rủi ro và giới hạn** — Khác biệt phiên bản, quyền, cơ chế ánh xạ và mức quan sát nội bộ.

## M5 — Rules & Knowledge

- **Mục tiêu và phạm vi** — Quản lý Rules và Knowledge theo hợp đồng chung.
- **Tasks** — Rules Inventory và Initialization, Rules Conflict Detection, Knowledge Inventory và Initialization, Knowledge Freshness Review, AGENTS.md Maintenance, Context Optimization.
- **Deliverables và nghiệm thu** — Quy trình kiểm kê, khởi tạo, báo cáo xung đột và độ mới. Phát hiện trường hợp mẫu có xung đột hoặc stale, bảo toàn nội dung và cho phép truy về nguồn chuẩn.
- **Evidence** — Kịch bản có và không có xung đột, trường hợp knowledge quá hạn, diff và biên bản so sánh ngữ cảnh.
- **Rủi ro và giới hạn** — Xung đột ngữ nghĩa cần người xem xét và hạn độ mới phụ thuộc nguồn.

## M6 — Pilot & Release

- **Mục tiêu và phạm vi** — Chứng minh khả năng áp dụng thực tế và đánh giá điều kiện phát hành v1.0.0.
- **Tasks** — Clean Project Pilot, Existing Project Pilot, Multi-Stack Compatibility, Multi-Agent Real Task Verification, Token và Context Benchmark, Installation và Uninstallation, Cross-Machine Portability, Documentation, Release v1.0.0.
- **Deliverables và nghiệm thu** — Kết quả pilot và ma trận bao phủ [các stack mục tiêu](requirements.md), benchmark có baseline, hướng dẫn cài/gỡ và di chuyển. Bao phủ project trống, project hiện hữu và mixed-stack. Phát hành cần phê duyệt riêng.
- **Evidence** — Danh sách môi trường, task mô phỏng công việc thực, cách đo token/ngữ cảnh, kết quả cài/gỡ và xác minh trên máy thứ hai.
- **Rủi ro và giới hạn** — Kết quả benchmark phụ thuộc workload, model và quyền quan sát. Ghi rõ mọi khoảng trống pilot khi đưa kết luận.

## Nguồn nghiên cứu M0

- M0.1 — [Vercel Skills CLI](https://github.com/vercel-labs/skills)
- M0.2 — [skills.sh và Find Skills](https://skills.sh/)
- M0.3 — [Agent Skills Specification](https://agentskills.io/specification)
- M0.4 — [AGENTS.md](https://agents.md/)
- M0.5 — [Codex](https://developers.openai.com/codex/), [Cursor](https://cursor.com/docs), [Kiro](https://kiro.dev/docs/), [Antigravity](https://antigravity.google/docs)

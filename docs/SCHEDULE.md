# Quy trình Development Schedule

Paseo Schedules có thể gọi quy trình này trong checkout của repository. Mỗi lượt xử lý task hiện tại thuộc milestone đã duyệt. Tệp này là hợp đồng vận hành cho lượt chạy.

## Đầu lượt và quyền ghi

1. Đọc [AGENTS.md](../AGENTS.md), [STATE.md](STATE.md), [roadmap](roadmap.md), [các quyết định liên quan](decisions.md) và [mô hình bảo mật](security-model.md). Kiểm tra repository, branch và trạng thái working tree. Giữ nguyên thay đổi của người dùng.
2. Xác nhận task hiện tại thuộc approved milestone và chưa có trong Completed tasks. Nếu task đã hoàn thành, đối chiếu evidence và con trỏ tiến độ. Không thực hiện lại. Nếu state là `AWAITING_APPROVAL` hoặc `BLOCKED`, chỉ tiếp tục sau khi có phê duyệt hoặc điều kiện tháo chặn tương ứng. Với `COMPLETED`, kết thúc lượt. Với `IN_PROGRESS` từ lượt trước, đối chiếu phần đã thực hiện và evidence trước khi tiếp tục.
3. Trước mọi thao tác ghi, xác minh rằng mọi agent có thể ghi được điều phối qua cùng khóa hoặc cơ chế độc quyền đã được kiểm chứng. Trên các worktree dùng chung Git common directory, lấy đường dẫn bằng `git rev-parse --path-format=absolute --git-common-dir`, rồi tạo thư mục `pss-run.lock` bên trong bằng một lệnh `mkdir` nguyên tử. Quyền ghi chỉ được cấp khi lệnh thành công. Lưu định danh lượt, checkout và thời điểm vào khóa. Nếu khóa đã tồn tại, đường dẫn không xác minh được hoặc không thể chứng minh độc quyền giữa các checkout, dừng ghi và báo cáo trong kết quả lượt chạy. Giữ khóa cũ cho tới khi người điều phối xác minh chủ khóa đã ngừng và xử lý.
4. Sau khi lấy khóa, đọc lại state, kiểm tra thay đổi và phạm vi để tránh dùng thông tin đọc trước khóa đã lỗi thời. Chuyển state sang `IN_PROGRESS` khi bắt đầu task. Giữ khóa trong toàn bộ lượt ghi, kể cả khi chạy công cụ con có quyền ghi. Chỉ chủ khóa được giải phóng khóa sau khi hoàn tất kiểm tra và ghi evidence.

Khóa này phối hợp các agent cùng tuân thủ quy trình trên cùng Git common directory. Các clone riêng, filesystem có ngữ nghĩa tạo thư mục chưa xác minh hoặc tác nhân ghi ngoài quy trình cần điều phối độc quyền riêng. Khi không có quyền ghi, ghi blocker trong đầu ra lượt chạy và để chủ khóa hoặc lượt có quyền ghi cập nhật STATE.md.

## Thực hiện và bàn giao

1. Chỉ làm task trong phạm vi được duyệt. Không tự ghi đè nội dung hiện có, thay đổi môi trường global hoặc dự án khác, đụng credentials, hay tự động chạy scripts chưa được đánh giá từ external Skills. Không commit, push hoặc release khi chưa có quyền tương ứng.
2. Xác minh deliverables theo tiêu chí milestone. Ghi cách kiểm tra, kết quả, phiên bản hoặc môi trường liên quan, giới hạn và đường dẫn evidence. Nếu gặp blocker hoặc security risk, dừng thao tác, ghi báo cáo và đặt `BLOCKED` khi còn quyền ghi. Ghi rõ điều kiện tiếp tục.
3. Trước khi kết thúc, cập nhật [STATE.md](STATE.md) và evidence. Khi còn task trong milestone, cập nhật Completed tasks, Pending tasks và đặt task kế tiếp thành `READY`. Task đang dang dở giữ `IN_PROGRESS` với bước tiếp tục cụ thể. Chỉ ghi Completed khi có evidence tương ứng.
4. Khi milestone hoàn thành, tạo Closure Report mới trong `docs/reports/` và liên kết trong state. Chuyển sang `AWAITING_APPROVAL` trừ khi đã có quyền người dùng cấp trước và mọi điều kiện chuyển tiếp đều đạt. Ghi lại bằng chứng phê duyệt trước khi mở milestone mới. Sau khi người dùng chấp nhận kết thúc roadmap, dùng `COMPLETED`.
5. Kiểm tra lại state và deliverables, rồi giải phóng khóa của lượt.

## Closure Report

Mỗi report ghi objectives, scope, tasks, deliverables, acceptance criteria, verification evidence, risks, limitations và một kết luận `GO`, `CONDITIONAL GO` hoặc `NO-GO`. Nêu điều kiện còn mở nếu có. Kết luận đánh giá độ sẵn sàng. Việc mở milestone kế tiếp cần phê duyệt của người dùng, có thể được cấp trước với điều kiện.

## Quyền phát triển qua đêm

1. [PSS-09](decisions.md#pss-09--quyền-phát-triển-qua-đêm) ghi quyền người dùng cấp cho các task M1–M2 và các giới hạn an toàn. Thực hiện M1 theo thứ tự [roadmap](roadmap.md#m1--workspace-foundation), bắt đầu từ Workspace Contract. Áp dụng mô hình bảo mật và quy trình khóa cho từng lượt.
2. Tại M1 Closure, đối chiếu từng acceptance criterion và liên kết verification evidence trong Closure Report và state. Chỉ đặt M2 thành current milestone và approved scope, với task đầu tiên của M2 ở `READY`, khi mọi tiêu chí đạt `PASS`, Closure Report kết luận `GO`, evidence đầy đủ, phạm vi giữ nguyên và không có blocker, security risk hoặc quyết định kiến trúc cần người dùng duyệt. Nếu kết luận `CONDITIONAL GO` hoặc `NO-GO`, giữ M1 ở `AWAITING_APPROVAL` và dừng. Nếu bất kỳ điều kiện chuyển tiếp nào chưa đạt, giữ nguyên phạm vi M1 và báo rõ điều kiện còn thiếu.
3. Tại M2 Closure, liên kết Closure Report, chuyển state sang `AWAITING_APPROVAL` và dừng trước M3. Giữ nguyên các điều kiện verification M0 đã chuyển cho M3 và M4.
4. Trong quyền Git của PSS-09, xác minh repository, branch, đích push và trạng thái remote trước khi ghi Git. Chỉ stage và commit thay đổi đã kiểm tra thuộc checkpoint hoặc closure được duyệt. Chỉ push thông thường lên `main` của `anmeo2204/project-skills-system`. Khi push thất bại hoặc remote có thay đổi ngoài dự kiến, dừng và báo cáo. Giữ khóa xuyên suốt lần ghi và giải phóng theo quy trình.

## Chạy lại Bootstrap

Nếu Closure Report và bộ tài liệu đã có, đối chiếu mục Bootstrap trong Completed tasks và giữ nguyên state kể cả khi milestone hoặc task đã tiến triển. Nếu Bootstrap còn thiếu, lấy khóa, kiểm kê những phần hiện có và chỉ bổ sung phần thiếu. Khi tài liệu hiện có mâu thuẫn với trạng thái bàn giao, ghi blocker để người dùng xử lý thay vì reset hoặc ghi đè state.

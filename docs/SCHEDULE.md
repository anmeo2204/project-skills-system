# Quy trình Development Schedule

Paseo Schedules có thể gọi quy trình này trong checkout của repository. Mỗi lượt xử lý task hiện tại thuộc milestone đã duyệt. Tệp này là hợp đồng vận hành cho lượt chạy.

Development Runner đang tạm dừng. Theo [PSS-12](decisions.md#pss-12--direct-agent-development), phiên trực tiếp dùng các bước kiểm tra đầu lượt, khóa ghi, xác minh, checkpoint và cổng chuyển milestone bên dưới. Phiên trực tiếp có thể tiếp tục qua nhiều task đủ điều kiện trong cùng lượt. Giữ quy trình Schedule để có thể dùng lại khi người dùng yêu cầu.

Sau A5, nếu STATE là `MAINTENANCE_MODE`, mọi lượt phát triển tự động kết thúc trước bước lấy khóa hoặc ghi. Phiên bảo trì được người dùng cấp phạm vi riêng vẫn dùng quy trình khóa và xác minh bên dưới. [Maintenance Policy](maintenance.md)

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

[PSS-09](decisions.md#pss-09--quyền-phát-triển-qua-đêm) lưu quyền lịch sử cho M1–M2, gồm cổng tự chuyển từ M1 và điểm dừng M2 Closure. Người dùng đã chấp nhận kết quả hai milestone và thay thế quyền này bằng PSS-10.

## Quyền triển khai roadmap còn lại

1. Áp dụng [PSS-10](decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại), [mô hình bảo mật](security-model.md) và quy trình khóa cho mỗi lượt. Lượt bàn giao ghi nhận phê duyệt và thiết lập M3 ở `READY`. Lượt kế tiếp mới bắt đầu Skills CLI verification. Thực hiện các task theo [roadmap](roadmap.md) và giới hạn xác minh từng milestone ghi trong PSS-10.
2. Chỉ tự chuyển M3 → M4, M4 → M5 hoặc M5 → M6 khi mọi acceptance criteria đạt `PASS`, Closure Report kết luận `GO`, verification evidence đầy đủ, công việc nằm trong phạm vi đã cấp, và không có blocker, security risk chưa xử lý hoặc quyết định kiến trúc quan trọng chưa được phê duyệt. Đối chiếu từng tiêu chí với evidence trong Closure Report trước khi cập nhật state.
3. Khi đủ điều kiện, liên kết Closure Report và PSS-10 trong state, đặt milestone kế tiếp làm current milestone và approved scope, cập nhật các milestone còn được cấp trước và đặt task đầu tiên ở `READY`. Nếu Closure Report kết luận `CONDITIONAL GO` hoặc `NO-GO`, hoặc điều kiện chuyển tiếp còn thiếu, giữ nguyên milestone, ghi điều kiện còn mở và dừng ở `AWAITING_APPROVAL` để chờ người dùng. Dùng `BLOCKED` cho blocker phát sinh trong khi thực hiện task theo quy trình trên.
4. Tại M6 Release Gate, lập M6 Closure Report và Final Project Acceptance Report. Tổng hợp verification evidence, limitations và unresolved risks, chuẩn bị Release Candidate trong phạm vi được phép, và ghi kết luận theo kết quả thực tế. Liên kết báo cáo trong state, đặt `AWAITING_APPROVAL`, rồi commit và push kết quả đã xác minh cùng state. Dừng tại cổng này và chờ quyền phát hành v1.0.0 riêng của người dùng.
5. Trước khi ghi Git, xác minh repository, branch, đích push và trạng thái remote. Chỉ stage và commit bàn giao governance hoặc thay đổi M3–M6 đã kiểm tra. Chỉ push thông thường lên `main` của `anmeo2204/project-skills-system` theo giới hạn PSS-10. Nếu push thất bại hoặc remote có thay đổi ngoài dự kiến, dừng và báo cáo. Giữ khóa qua bước xác minh cuối và giải phóng theo quy trình.

## Chạy lại Bootstrap

Nếu Closure Report và bộ tài liệu đã có, đối chiếu mục Bootstrap trong Completed tasks và giữ nguyên state kể cả khi milestone hoặc task đã tiến triển. Nếu Bootstrap còn thiếu, lấy khóa, kiểm kê những phần hiện có và chỉ bổ sung phần thiếu. Khi tài liệu hiện có mâu thuẫn với trạng thái bàn giao, ghi blocker để người dùng xử lý thay vì reset hoặc ghi đè state.

## Kiểm thử runtime tại M4 và M6

Áp dụng [PSS-11](decisions.md#pss-11--kiểm-thử-runtime-đã-xác-thực) dưới quyền phát triển hiện hành của PSS-10. Trước mỗi phiên kiểm thử, xác minh workspace fixture, phiên tách biệt, xác thực native, cấu hình theo phiên, sandbox, đích ghi và quyền mạng theo [mô hình bảo mật](security-model.md#kiểm-tra-runtime-đã-xác-thực-tại-m4-và-m6). Giữ `pss-run.lock` khi cập nhật repository và evidence.

Chạy smoke test tối thiểu để xác nhận model invocation khi cần xác minh đường chạy. Ghi kết quả và giới hạn của phép thử riêng với bằng chứng nghiệm thu. Nếu tháo được blocker, đặt task hiện tại về `READY`. Nếu thiếu cơ chế đáp ứng ranh giới an toàn, ghi nguyên nhân và giữ `BLOCKED`. Tiếp tục áp dụng các cổng tự chuyển milestone, toàn bộ verification gaps và M6 Release Gate tại PSS-10.

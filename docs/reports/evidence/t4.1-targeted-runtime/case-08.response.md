Tôi sẽ dùng skill `manage-project-skills` để rà soát quy trình của project và bổ sung những skill có nhu cầu rõ ràng.

Ledger đã có test cho parser và hành vi gửi lại batch. Tôi sẽ dùng skill `create-skill` để bổ sung quy trình chọn phép kiểm, khoanh vùng lỗi giữa CLI và API, rồi xác nhận hồi quy.

Đã thêm [verify-ledger-batches](<scratch> để khoanh vùng lỗi nhập batch giữa CLI và API, chọn test theo thay đổi, và xác nhận batch gửi lại vẫn giữ số tiền của lần ghi đầu tiên.

**Đánh giá độ bao phủ**

- **Đủ cho phạm vi hiện tại.** README, Rules, Knowledge và tài liệu hiện có bao phủ kiến trúc, phát triển Go, build, review, bảo mật, benchmark và release. Ledger chỉ có CLI và HTTP API nên kiểm chứng UI không áp dụng.
- **Còn thiếu hướng dẫn chẩn đoán và hồi quy.** Runbook và test đã có. Skill mới nối các bước từ đối chiếu `batch_id`, dựng fixture, chọn phép kiểm theo điểm vào đến chạy `make verify`. Bộ test hiện tại xác nhận parser với đầu vào hợp lệ và hành vi replay.
- **Giữ danh mục gọn.** Dùng `.agents/skills/` làm nguồn chuẩn và rà soát skill khi stack hoặc quy trình thay đổi. Khảo sát Go testing trên skills.sh cho thấy các ứng viên tập trung vào mẫu viết test tổng quát, trong khi nhu cầu hiện tại là kiểm chứng hành vi riêng của Ledger. [go-testing](https://www.skills.sh/integralist/agent-skills/go-testing), [go-table-driven-tests](https://www.skills.sh/tigrisdata/skills/go-table-driven-tests)

Đã kiểm tra metadata và các liên kết trong skill. `make verify`, hai test mục tiêu và smoke test CLI đều đạt với Go 1.27.1 trên máy local. CI khai báo Go 1.22.x. Việc Codex tự nạp skill trong phiên mới vẫn chưa được xác minh.
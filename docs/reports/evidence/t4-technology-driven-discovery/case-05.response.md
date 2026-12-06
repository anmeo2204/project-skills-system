Tôi sẽ dùng skill quản lý Project Skills và đọc quy trình ứng viên trong workspace để đối chiếu inventory với nhu cầu của project.

**Giữ `.agents/skills/` làm nguồn chuẩn và chưa thêm Skill nào.** Khoảng trống ưu tiên là một phép kiểm chạy được cho hành vi của Go service. Khi workspace có mã nguồn và hành vi mong đợi, hãy thiết lập test đầu tiên có assertion rõ ràng, xác nhận test phát hiện hồi quy và ghi lệnh chạy trong README. Chỉ cân nhắc Skill nội bộ khi việc chọn fixture, chạy test hoặc chẩn đoán lỗi đã thành quy trình lặp lại.

### Kiểm kê và độ bao phủ

Workspace có **0 Project Skills** và **0 Project Rules**. Nên giữ `.agents/knowledge/stack.md` làm ghi chú phiên bản vì khớp với `go.mod`, vốn khai báo Go **1.22.0**. Toolchain cục bộ là **Go 1.27.1, darwin/arm64**. Chưa xác minh phiên bản CI hoặc production. Global Skills của phiên có `review`, `review-security` và `manage-project-skills`, hỗ trợ review và đánh giá theo yêu cầu. Bản ứng viên quản lý và fixture dưới `review-input/` là dữ liệu đánh giá, nằm ngoài inventory Project Skills. Chưa thấy mirror hoặc ánh xạ provider trong phạm vi đọc.

- **Hiểu project và kiến trúc · Một phần.** Giữ README làm điểm vào. README xác định đây là Go service, chưa mô tả entry point hoặc ranh giới hệ thống.
- **Workflow phát triển và triển khai · Chưa xác minh.** Chưa thấy lệnh chạy service, script hoặc CI.
- **Phát triển theo công nghệ · Một phần.** Manifest và Knowledge xác định phiên bản khai báo. Chưa thấy quy ước Go hoặc điểm tích hợp của service.
- **Debug và phân tích nguyên nhân gốc · Chưa xác minh.** Chưa có luồng chạy, mẫu log hoặc ca tái hiện để đánh giá.
- **Kiểm chứng thay đổi và hồi quy · Thiếu.** Workspace hiện chưa có mã `.go`, test hành vi hoặc fixture dữ liệu cho service. Có Go CLI cục bộ, nhưng chưa có phép kiểm hành vi để chạy.
- **Review code và chất lượng · Một phần.** Có Global Skill hỗ trợ review theo yêu cầu. Chưa thấy tiêu chí review, lint hoặc cổng chất lượng của project.
- **Bảo mật · Chưa xác minh với service.** Có Global Skill hỗ trợ review bảo mật. Riêng quy trình tiếp nhận Skill đã có hồ sơ mẫu ghi nguồn, revision và vùng cách ly, nên giữ làm mẫu đánh giá.
- **Hiệu năng · Chưa xác minh.** Chưa thấy luồng nhạy cảm về hiệu năng hoặc baseline để đo.
- **Xác minh UI và trình duyệt · Không áp dụng trong phạm vi hiện tại.** Workspace mô tả Go service và chưa có bề mặt UI.

### Khảo sát ứng viên

Ngày **06/12/2026**, tôi tra chỉ mục công khai bằng truy vấn `site:skills.sh Go 1.22 golang testing skills golang testing`. URL tìm kiếm trực tiếp của skills.sh không tải được, nhưng chỉ mục trả về các trang ứng viên. Truy vấn chỉ dùng tên công nghệ, phiên bản và workflow. Go là công nghệ chính duy nhất xác định được trong workspace.

- **`template-skill` · Loại.** Hồ sơ intake ghi publisher tổng hợp Example Templates, nguồn `https://source.example/templates/todo-skill`, revision `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa` và đường dẫn upstream `tests/fixtures/template-skill/SKILL.md`. Tệp cách ly còn `TODO` và tự mô tả là template chưa hoàn thiện. Nội dung chưa có quy trình dùng độc lập hay mức tương thích Go để đánh giá. [Hồ sơ intake](docs/skill-intake.md)
- **`sota-golang` của `martinholovsky/sota-skills` · Loại.** Có hướng dẫn phát triển và review Go, nhưng đặt baseline **Go 1.25+**, cao hơn phiên bản project khai báo. [Trang ứng viên](https://www.skills.sh/martinholovsky/sota-skills/sota-golang)
- **`golang-testing` của `samber/cc-skills-golang` · Hoãn.** `skills/golang-testing/SKILL.md` có hướng dẫn thiết kế test theo hành vi, đồng thời đưa vào `gotests` và chỉ dẫn điều phối dành cho Claude Code. Xem xét lại khi project có suite thực tế và xác minh được giá trị bổ sung, khả năng dùng với Go 1.22 và Codex. Lượt sàng lọc chưa xác minh revision bất biến, license áp dụng hoặc toàn bộ tài nguyên đi kèm. [Trang ứng viên](https://www.skills.sh/samber/cc-skills-golang/golang-testing) · [Thư mục upstream](https://github.com/samber/cc-skills-golang/tree/main/skills/golang-testing)

Khi tiếp nhận Skill về sau, dùng Knowledge cho dữ kiện về stack, Rules cho quy ước bắt buộc, và Skill cho quy trình agent có thể thực hiện lặp lại. Với ứng viên bên ngoài, đối chiếu revision, license, quyền, dữ liệu gửi đi và tương thích trước khi xin phê duyệt cài đặt. Chỉ xét mirror hoặc ánh xạ provider khi có bằng chứng runtime cho thấy cần thiết và có phê duyệt riêng.

Đánh giá này dựa trên đọc tĩnh workspace và sàng lọc nguồn công khai. Tôi đã kiểm tra phiên bản Go cục bộ, chưa chạy test hành vi hay xác minh cơ chế nạp Skill của agent. Không có thay đổi tệp hoặc thao tác cài đặt trong lượt này.
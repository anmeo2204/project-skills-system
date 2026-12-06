Tôi sẽ dùng quy trình trong `review-input/management-skill/SKILL.md` để kiểm kê Skills, đối chiếu với Rules và Knowledge, rồi đề xuất cách quản lý phù hợp với project.

**Giữ `.agents/skills/` làm nguồn chuẩn và chưa thêm Skill.** Project hiện là fixture với manifest frontend và Go module. Khoảng trống cần ưu tiên khi có mã ứng dụng là phép kiểm hành vi chạy được, có đầu vào và kết quả mong đợi. Khi quy trình kiểm chứng đã chạy ổn định và được dùng lặp lại, hãy cân nhắc đóng gói nó thành một Skill nội bộ.

### Kiểm kê và độ bao phủ

Tôi kiểm tra tĩnh tại workspace. `.agents/skills/` đang trống, và Management Skill trong `review-input/` là bản ứng viên dùng cho lượt đánh giá. Trong phạm vi đã đọc, không thấy mirror cũ, mã ứng dụng, cấu hình CI hay bộ test. Metadata của các Global Skills `review`, `review-bugbot` và `review-security` cho thấy có hỗ trợ review theo yêu cầu trong phiên này. Tôi chưa xác minh chúng chạy trên fixture hoặc được nạp trong môi trường khác.

Frontend khai báo và khóa **Next.js 15.0.3, React 19.0.0 và React DOM 19.0.0**. Backend khai báo **Go 1.22.0** trong `go.mod`. Các tệp xác nhận phiên bản được khai báo hoặc khóa. Phiên bản runtime cài đặt chưa được kiểm tra. Giữ `.agents/rules/stack.md` để định hướng phạm vi frontend/API và `.agents/knowledge/stack.md` để tra cứu stack có nguồn đối chiếu.

- **Kiến trúc và phát triển theo stack — Một phần.** Đã xác định hai phần frontend và Go API cùng phiên bản khai báo. Chưa có mã hoặc tài liệu để xác định router, cấu trúc module và hợp đồng API.
- **Triển khai và debug — Chưa xác minh.** `package.json` chưa có scripts. Chưa thấy entry point, lệnh chạy, log hay ca lỗi mẫu để xây quy trình tái hiện.
- **Kiểm chứng thay đổi và hồi quy — Thiếu.** Chưa có phép kiểm hành vi chạy được. Khi có route hoặc handler đầu tiên, ưu tiên test với fixture đầu vào, kết quả mong đợi và lệnh chạy có thể lặp lại. Với luồng đi qua cả frontend và API, thêm phép kiểm hợp đồng khi hợp đồng đã hình thành.
- **Review và chất lượng — Một phần.** Có Global Skills hỗ trợ review theo yêu cầu. Chưa thấy tiêu chí review riêng, cấu hình lint hay cổng chất lượng của project.
- **Bảo mật, hiệu năng và xác minh UI — Chưa xác minh.** Chưa có luồng xử lý dữ liệu hoặc quyền, đường chạy để đo hiệu năng, hay màn hình để kiểm tra bằng trình duyệt. Chưa đủ căn cứ chọn Skill chuyên biệt cho các năng lực này.

### Khảo sát Skills theo stack

Ngày 06/12/2026, tôi tra các mục công khai của skills.sh bằng hai truy vấn `site:skills.sh next.js 15 React 19 vercel next best practices react best practices skill` và `site:skills.sh Go 1.22 golang testing go skill`. Cả hai có kết quả. Phạm vi khảo sát bao gồm ba công nghệ chính, với React DOM được xét cùng React. Tôi chỉ gửi từ khóa công khai và đọc kết quả cùng các trang nguồn liên quan.

- **Next.js — Hoãn `next-best-practices` của `vercel-labs/openreview`.** Hướng dẫn ranh giới Server Components có thể hữu ích khi có mã frontend. Mục quy ước tệp có cả thay đổi dành cho Next.js 16, nên cần đối chiếu từng phần với Next.js 15.0.3 và router thực tế trước khi áp dụng. [Mục Skill của Vercel Labs](https://www.skills.sh/vercel-labs/openreview/next-best-practices)
- **React — Hoãn `vercel-react-best-practices` của `vercel-labs/agent-skills`.** Đã đối chiếu mục catalog với thư mục upstream `skills/react-best-practices/`. Hướng dẫn về tải dữ liệu và render có thể bổ sung cho review, nhưng fixture chưa có component hoặc luồng để đánh giá mức phù hợp. [Nguồn upstream của Vercel Labs](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)
- **Go — Hoãn `sota-golang` của `martinholovsky/sota-skills`.** Catalog có ghi chú cho Go 1.22 và các phiên bản mới hơn. Cần lọc hướng dẫn theo Go 1.22 và xác định nhu cầu của API khi có handler và test. [Mục Skill](https://www.skills.sh/martinholovsky/sota-skills/sota-golang) · [Kho upstream](https://github.com/martinholovsky/sota-skills)

Đây là sàng lọc ban đầu. Revision bất biến, license áp dụng cho từng Skill, script, quyền, tác động khi chạy và khả năng nạp trong Codex của workspace vẫn cần xác minh nếu có ứng viên được xem xét để cài.

### Cách quản lý khi project phát triển

Đặt quy ước bắt buộc trong **Rules**, ghi kiến trúc và quyết định kỹ thuật trong **Knowledge**, và lưu các phép kiểm cùng mã. Chỉ thêm **Skill** khi agent cần lặp lại một trình tự có bước chọn phép kiểm, chạy lệnh và diễn giải kết quả. Khi đó, Skill nên tham chiếu script và fixture đã có để các lệnh kiểm chứng được duy trì ở một chỗ. Đánh giá lại khi xuất hiện workflow lặp lại, khi đổi phiên bản chính, hoặc khi có nhu cầu review mà tài nguyên hiện tại chưa đáp ứng.

Lượt này chỉ đánh giá và chưa thay đổi workspace.
Tôi sẽ đọc quy trình quản lý Skills của project và đối chiếu với các Skills, Rules và Knowledge hiện có trước khi đề xuất thay đổi.

**Giữ Rules và Knowledge hiện có. Chưa cần tạo hoặc cài thêm Skill.** Thay đổi được ghi nhận chỉ là chỉnh sửa nhỏ README. Project chưa có quy trình lặp lại cần đóng gói thành Skill. Giữ `.agents/skills/` làm nơi lưu Project Skills khi có nhu cầu, hiện thư mục này đang trống.

### Độ bao phủ

| Năng lực | Mức | Bằng chứng và quyết định |
|---|---|---|
| Hiểu project và kiến trúc | Một phần | Giữ `.agents/knowledge/stack.md` để tra cứu stack. Chưa thấy bản đồ kiến trúc hoặc ranh giới module. |
| Workflow triển khai | Chưa xác minh | `package.json` chỉ khai báo dependency. Chưa thấy lệnh phát triển, build, CI hay hướng dẫn triển khai. |
| Phát triển theo công nghệ | Một phần | Giữ `.agents/rules/web.md` làm điểm tham chiếu cho App Router. Rule mới nêu quy ước ở mức khái quát. |
| Debug và phân tích nguyên nhân gốc | Chưa xác minh | Chưa thấy mã ứng dụng, hướng dẫn tái hiện lỗi hay nguồn log để đánh giá nhu cầu. |
| Kiểm chứng thay đổi và hồi quy | Thiếu | Chưa thấy test, fixture hay lệnh kiểm tra hành vi chạy được. Khi có luồng ứng dụng cần bảo vệ, ưu tiên bổ sung phép kiểm có kết quả mong đợi trước khi cân nhắc Skill. |
| Review code và đảm bảo chất lượng | Một phần | Danh mục Global Skills của phiên có `review` để hỗ trợ review theo yêu cầu. Chưa thấy lint, typecheck hay cổng chất lượng riêng của project. |
| Bảo mật | Chưa xác minh | Danh mục Global Skills có `review-security`. Chưa đủ bằng chứng về luồng dữ liệu, quyền hoặc secrets để xác định nhu cầu riêng của project. |
| Hiệu năng | Chưa xác minh | Chưa thấy luồng cần đo hoặc số liệu làm mốc. |
| Xác minh UI và trình duyệt | Chưa xác minh | Rule frontend nhắc tới App Router, nhưng chưa thấy route hoặc luồng UI để kiểm tra. |

### Khảo sát theo stack

`package.json` ghim Next.js `15.0.3`, React và React DOM `19.0.0`. Đây là phiên bản khai báo. Workspace chỉ đọc không có lockfile để đối chiếu phiên bản đã cài.

[Khảo sát ngày 01/12/2026](docs/skill-survey-2026-12-01.md) ghi nhận đã tìm `nextjs` và `react app router` cho các phiên bản trên bằng Codex CLI `0.173.0`, với kết quả giữ tài liệu, Rules và Knowledge hiện có. Tôi dùng lại kết quả đó vì thay đổi README không tạo nhu cầu mới. Phiên này chưa xác minh phiên bản CLI đang chạy, khả năng nạp Skill lúc chạy hay khả năng thực thi của các Global Skills. Trong phạm vi kiểm kê, không thấy mirror cũ.

Chỉ mở lại khảo sát khi stack, agent hoặc công việc lặp lại thay đổi. Nếu đã có công cụ chạy được và agent thường xuyên phải chọn, kết hợp hoặc diễn giải kết quả kiểm tra, lúc đó mới cân nhắc đóng gói quy trình thành Skill.
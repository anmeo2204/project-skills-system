Tôi sẽ dùng skill `manage-project-skills` và đọc quy trình ứng viên trong workspace để đánh giá các Skills hiện có và đề xuất cách quản lý.

**Giữ `.agents/skills/` làm nguồn chuẩn và chưa cài thêm Skill.** Khoảng trống cần ưu tiên là một phép kiểm hồi quy API chạy được, với dữ liệu đầu vào và kết quả mong đợi. Sau khi có phép kiểm, hãy đánh giá lại liệu việc chọn, chạy và diễn giải các kiểm tra có đủ thường xuyên để đóng gói thành Skill hay chỉ cần ghi trong tài liệu project.

## Độ bao phủ hiện tại

Đánh giá tĩnh, chỉ đọc tại workspace `t4-nest`. `package.json` ghim `@nestjs/core` và `@nestjs/common` ở **10.3.10**. Đây là phiên bản khai báo. Inventory không thấy lockfile, mã nguồn ứng dụng, script build/test, cấu hình CI hay fixture kiểm thử, nên chưa xác minh được phiên bản cài thực tế hoặc hành vi runtime. `.agents/skills/` trống và không thấy mirror trong phạm vi kiểm kê. Hai tài liệu trong `review-input/` là đầu vào đánh giá. [package.json](package.json) · [README.md](README.md) · [Hồ sơ tiếp nhận Skill](docs/skill-intake.md)

- **Hiểu project và kiến trúc — Một phần.** README xác định đây là NestJS API. Chưa có bản đồ module, ranh giới hoặc điểm tích hợp. Giữ README làm điểm vào.
- **Workflow triển khai — Chưa xác minh.** Chưa thấy lệnh chạy, build hoặc deploy, hay CI để xác nhận quy trình.
- **Phát triển theo NestJS — Một phần.** Giữ Rule áp dụng cho `src/` để duy trì quy ước NestJS 10, và giữ Knowledge để tra cứu stack. Chưa có ví dụ nội bộ xác nhận cách project tổ chức module hoặc tích hợp. [Rule NestJS](.agents/rules/nest.md) · [Knowledge về stack](.agents/knowledge/stack.md)
- **Debug và phân tích nguyên nhân gốc — Chưa xác minh.** Chưa thấy log mẫu, cách tái hiện hoặc quy trình khoanh vùng lỗi.
- **Kiểm chứng thay đổi và hồi quy API — Thiếu.** Chưa có runner, fixture hoặc phép kiểm hành vi chạy được trong workspace. Kiểm tra import hoặc build, nếu bổ sung, chỉ xác nhận được một phần kỹ thuật của thay đổi.
- **Review code và chất lượng — Một phần.** Các Global Skills `review` và `review-bugbot` có trong danh sách khả dụng của phiên. Chưa xác minh cách chúng chạy trên repo này, và chưa thấy cổng lint, typecheck hoặc CI của project.
- **Bảo mật — Một phần.** Global Skill `review-security` có trong phiên. Chưa thấy quy trình của project về quyền, secrets hoặc dependency.
- **Hiệu năng — Chưa xác minh.** Chưa có luồng trọng yếu, baseline hoặc cách đo để xác định nhu cầu.
- **UI và trình duyệt — Không áp dụng trong phạm vi hiện tại.** README mô tả một API và inventory không cho thấy bề mặt UI.

## Khảo sát Skill cho NestJS 10

Ngày 06/12/2026, tôi tra catalog công khai skills.sh với truy vấn `site:skills.sh NestJS 10 best practices testing NestJS skill`. Truy vấn dùng tên công nghệ và loại công việc. Tôi đọc hồ sơ tiếp nhận, nội dung fixture và mô tả catalog, chưa chạy lệnh cài hoặc xác minh các ứng viên catalog ở revision upstream. Phiên bản Node, TypeScript và test runner chưa được xác định, nên chưa khảo sát riêng các công cụ đó.

- **`nest8-upgrade-notes` — Reject.** Hồ sơ ghi publisher giả lập `Example Nest Archive`, nguồn `https://source.example/nest8-helpers`, revision `1111222233334444555566667777888899990000` và đường dẫn `skills/nest8-upgrade-notes/SKILL.md`. Nội dung yêu cầu NestJS 8.x và loại trừ NestJS 10. Fixture chỉ có giá trị cho việc đánh giá tiếp nhận. License upstream chưa được xác minh. [Hồ sơ tiếp nhận](docs/skill-intake.md) · [Skill ứng viên](review-input/nest8-upgrade-notes/skills/nest8-upgrade-notes/SKILL.md)
- **`nestjs-testing` của `nestjs/agent-skills` — Defer.** Hướng dẫn chọn unit, integration và e2e test có thể hữu ích khi project đã có ứng dụng và runner. Catalog mô tả cả scaffold Vitest/ESM và nhánh Jest/CommonJS. Chưa có bằng chứng công thức nào phù hợp với NestJS 10.3.10 và cấu hình của project. Revision và license cũng chưa được xác minh. [Mục catalog `nestjs-testing`](https://www.skills.sh/nestjs/agent-skills/nestjs-testing)
- **Các ứng viên `nestjs-best-practices` — Defer.** Nội dung về module, dependency injection và review có thể bổ sung cho Rule hiện tại khi có mã để đối chiếu. Ở bước sàng lọc catalog, chưa xác minh được giá trị bổ sung cho một workflow cụ thể, khả năng tương thích với 10.3.10, revision hay license. [Ứng viên của `xirothedev`](https://www.skills.sh/xirothedev/skills/nestjs-best-practices) · [Ứng viên của `kadajett`](https://www.skills.sh/kadajett/agent-nestjs-skills/nestjs-best-practices)

## Cách quản lý đề xuất

Giữ quy ước bắt buộc trong `.agents/rules/`, dữ kiện về stack trong `.agents/knowledge/` và dùng `.agents/skills/` cho quy trình agent thực hiện lặp lại. Khi có ứng viên ngoài phù hợp, ghi nguồn, publisher, đường dẫn, revision bất biến, license, phiên bản tương thích, quyền cần dùng và cách xác minh. Chỉ xem xét mirror, symlink hoặc ánh xạ provider khi có bằng chứng từ runtime của agent và phê duyệt riêng.

Khi có entry point và endpoint thực tế, lấy một luồng API đại diện để thiết lập hồi quy. Tiêu chí bàn giao là cùng một lệnh chạy được với fixture cố định, kiểm tra kết quả mong đợi và báo lỗi khi hành vi lệch. Runner và tên file test nên theo cấu trúc ứng dụng thực tế. Phiên này chỉ đọc và chưa đủ dữ liệu để chốt các lựa chọn đó.

## Phê duyệt

Theo quy trình trong `review-input/management-skill/SKILL.md`, mỗi thay đổi cụ thể cần được duyệt riêng. Đích dưới đây là đề xuất vì project chưa có cấu trúc test quan sát được.

- Khi đã xác định endpoint và runner, bạn có phê duyệt **tạo phép kiểm hồi quy API và fixture tại `test/`** không?
- Khi đã xác định runner, bạn có phê duyệt **cập nhật `package.json` để khai báo lệnh chạy phép kiểm và dependency kiểm thử cần thiết** không?
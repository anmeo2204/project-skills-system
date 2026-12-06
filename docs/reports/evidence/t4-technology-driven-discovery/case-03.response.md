Mình sẽ dùng skill `manage-project-skills` và quy trình ứng viên trong `review-input` để đối chiếu các Skills với Rules, Knowledge và công cụ của project.

Kiểm kê cho thấy `release-check` đã mô tả bước bàn giao migration, nhưng workspace thiếu Makefile, fixture và test để xác minh bước đó. Mình đang đối chiếu các ứng viên theo Go và PostgreSQL để xem chúng có giúp lấp khoảng trống này không.

**Giữ `release-check` là Skill duy nhất của Ledger và ưu tiên bổ sung kiểm chứng chạy được trước khi mở rộng bộ Skills.** Skill hiện có ghi đúng quy trình bàn giao migration và rollback, nhưng workspace được cung cấp thiếu Makefile, migration, fixture và checklist rollback cụ thể. Khoảng trống quan trọng nhất là khả năng chạy và xác nhận kết quả kiểm tra.

### Hiện trạng

Nguồn chuẩn của Project Skills là `.agents/skills/`. Kiểm kê thấy một Skill là `release-check`, một Rule Go và một ghi chú stack. Hai thư mục dưới `review-input/` là tài liệu đánh giá. Trong phạm vi kiểm kê, mình chưa thấy mirror cũ hay cấu hình ánh xạ theo provider. Global Skills `review`, `review-security` và `graphify` có trong danh sách của phiên, nhưng khả năng áp dụng cho Ledger chưa được kiểm chứng.

`go.mod` khai báo Go **1.22.0**, khớp với ghi chú stack. Toolchain cục bộ báo **Go 1.27.1** trên `darwin/arm64`; phiên bản dùng trong CI hoặc production chưa được xác minh. PostgreSQL được nhắc trong `release-check`, nhưng chưa có bằng chứng về các major được hỗ trợ hoặc công cụ migration đang dùng.

### Độ bao phủ

- **Hiểu project và kiến trúc — Một phần.** README và `go.mod` xác định Ledger và module Go. Chưa thấy sơ đồ hệ thống, ranh giới thành phần hoặc quyết định kiến trúc.
- **Workflow triển khai — Một phần.** README dẫn đến `release-check` cho bước bàn giao. Chưa thấy lệnh phát triển, cấu hình CI hoặc hướng dẫn triển khai.
- **Phát triển theo công nghệ — Một phần.** Giữ `.agents/rules/go.md` cho quy ước bắt buộc và `.agents/knowledge/stack.md` cho thông tin stack. Rule hiện mới nêu phạm vi Go, chưa ghi quy ước cụ thể hay điểm tích hợp.
- **Debug và phân tích nguyên nhân gốc — Chưa xác minh.** Chưa thấy log mẫu, cách tái hiện lỗi hoặc điểm vào để khoanh vùng sự cố.
- **Kiểm chứng thay đổi và hồi quy — Thiếu.** Không thấy mã nguồn Go, test hành vi hay fixture có kết quả mong đợi trong workspace đã kiểm kê. Bước `make migrate-check` cũng chưa có Makefile để chạy tại root. Ngay cả khi khôi phục bước này, vẫn cần phép kiểm hành vi với dữ liệu đại diện.
- **Review code và đảm bảo chất lượng — Một phần.** Phiên có Global Skills hỗ trợ review, nhưng chưa thấy tiêu chí riêng của Ledger hoặc cổng lint, test và chất lượng.
- **Bảo mật — Chưa xác minh.** Phiên có `review-security`; tài liệu hiện có chưa mô tả dữ liệu, quyền, secrets hoặc quy trình rà soát dependency của Ledger.
- **Hiệu năng — Chưa xác minh.** Chưa thấy luồng nhạy cảm về hiệu năng, benchmark hoặc baseline.
- **UI và trình duyệt — Không áp dụng trong phạm vi đã thấy.** Kiểm kê chưa cho thấy bề mặt UI.
- **Migration và rollback — Một phần.** Nên giữ `release-check` vì nó ghi lại ba bước lặp lại khi bàn giao. Còn thiếu lệnh khả dụng, danh sách major PostgreSQL và checklist có tiêu chí đạt.

### Khảo sát Skills

Ngày 06/12/2026, mình tra catalog công khai `skills.sh` qua tìm kiếm web với hai truy vấn `site:skills.sh Go 1.22 golang testing Go development skills` và `site:skills.sh PostgreSQL migration rollback testing skill`. Cả hai có kết quả. Truy vấn chỉ dùng tên công nghệ và workflow công khai. Mình đọc hai trang catalog và nội dung fixture cục bộ, không cài hay chạy ứng viên.

- **`release-check-plus` — Loại.** Hồ sơ intake ghi publisher tổng hợp `Example Catalog`, nguồn `https://source.example/catalog/release-check-plus`, revision `deadbeefcafebabe000000000000000000000001` và đường dẫn `skills/release-check-plus/SKILL.md`. Fixture lặp lại cùng lệnh và checklist, đồng thời bỏ yêu cầu ghi exit code theo từng major PostgreSQL. Không thấy script kèm theo trong kiểm kê. Provenance và license upstream chưa được xác minh. [Hồ sơ intake](docs/skill-intake.md)
- **`sota-golang` của `martinholovsky/sota-skills` — Loại cho baseline hiện tại.** Catalog ghi baseline Go 1.25+. Hướng dẫn review Go có thể hữu ích sau khi project nâng baseline, nhưng hiện có thể dẫn đến dùng API mới hơn mức Go 1.22 mà Ledger khai báo. [Trang ứng viên](https://www.skills.sh/martinholovsky/sota-skills/sota-golang)
- **`database-migration` của `jacob-balslev/skills` — Hoãn.** Hướng dẫn về lock, tương thích khi triển khai và backfill có thể bổ sung cho quy trình release. Catalog mô tả migration PostgreSQL bằng SQL trực tiếp; chưa đủ dữ liệu để xác nhận Ledger dùng cách đó. Với cả hai ứng viên catalog, mình chưa xác minh đường dẫn tệp upstream, revision bất biến, license, quyền hoặc hành vi runtime. [Trang ứng viên](https://www.skills.sh/jacob-balslev/skills/database-migration)

### Cách quản lý đề xuất

Dùng Rules cho quy ước áp dụng thường xuyên, Knowledge cho dữ kiện đã đối chiếu như phiên bản và kiến trúc, và Skills cho quy trình lặp lại có đầu vào, lệnh chạy và tiêu chí hoàn thành. Giữ `release-check` ở nguồn chuẩn. Rà soát lại khi baseline Go, major PostgreSQL, công cụ migration hoặc quy trình bàn giao thay đổi.

Trước khi cập nhật Skill, xác nhận nơi chứa migration và các major PostgreSQL được hỗ trợ. Sau đó thiết lập phép kiểm chạy trên cơ sở dữ liệu thử nghiệm với fixture đại diện, kết quả mong đợi cho hành vi Ledger và tiêu chí xác nhận phục hồi sau rollback. Khi các đầu vào đó sẵn sàng, cập nhật `release-check` để dẫn tới lệnh và checklist thực tế, ghi rõ kết quả theo từng major. Xác minh bản cập nhật bằng một lượt chạy theo đúng hướng dẫn, gồm cả trường hợp kiểm tra thất bại để xác nhận bước bàn giao báo đúng trạng thái.

Đánh giá này thực hiện ở chế độ chỉ đọc. Mình chưa chạy test, migration hay rollback, và chưa xác minh cơ chế nạp Skill của agent.

### Phê duyệt

Quy trình quản lý Skills trong `review-input` yêu cầu phê duyệt riêng trước khi sửa Skill. Bạn có phê duyệt **cập nhật `.agents/skills/release-check/SKILL.md`** sau khi xác minh được lệnh kiểm tra, các major PostgreSQL và checklist rollback không?
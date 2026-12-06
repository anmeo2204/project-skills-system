Tôi sẽ dùng quy trình quản lý Skills của project để rà soát những gì đã có, tìm chỗ còn thiếu và thêm skill phù hợp nếu có căn cứ.

Skill đáng thêm nhất là **`ledger-release`**, để chuẩn bị changelog, kiểm tra bản build và chạy smoke test cho CLI/API trước khi gắn tag. Tôi chưa thêm skill vì `.agents/skills/` chỉ có quyền đọc trong phiên này. Ngoài ra, checkout hiện thiếu mã Go và ca smoke test có kết quả mong đợi, nên quy trình release chưa thể kiểm chứng đầu cuối.

| Năng lực | Đánh giá |
|---|---|
| Kiến trúc và phát triển Go | Có mô tả CLI/HTTP API, quy ước Go và lệnh build. `go.mod` khai báo Go 1.22.0. Máy đang chạy Go 1.27.1, còn CI chưa ghim phiên bản. |
| Kiểm chứng và hồi quy | Thiếu phép kiểm hành vi chạy được trong checkout này. `make verify` thất bại vì `go test ./...` không tìm thấy package. |
| Review và bảo mật | Có quy ước review theo package và CI khai báo `govulncheck`. Công cụ này chưa có trên máy và workflow chưa khai báo bước cài. Phiên có skill review dùng chung, còn tích hợp với project chưa được xác minh. |
| Debug và hiệu năng | Chưa thấy quy trình tái hiện lỗi, fixture hoặc baseline. Chưa có bằng chứng về nhu cầu lặp lại để tách thành skill riêng. |
| UI và trình duyệt | Không áp dụng. Tài liệu kiến trúc mô tả CLI và HTTP API. |
| Release | Checklist tag, changelog và smoke đã có. Còn thiếu lệnh smoke, kết quả mong đợi và môi trường để xác minh tag. Checkout hiện không có metadata Git. |

Tôi đã tra [skills.sh](https://skills.sh/) theo Go 1.22 và quy trình release. `go-release` của `spf13/go-skills` là tài liệu tham khảo cho phát hành module và binary. Với checklist hiện tại của Ledger, skill nội bộ ngắn sẽ dễ duy trì hơn. Ứng viên `go-release-workflow` trong hồ sơ cách ly là fixture tổng hợp và cũng thiếu bước smoke cụ thể. [Mục `go-release` trên Skills](https://www.skills.sh/spf13/go-skills/go-release)

**Cách quản lý đề xuất:** Dùng `.agents/skills/` làm nguồn chuẩn và giữ quy ước Go, thông tin stack, lệnh kiểm chứng ở các tệp hiện có. Ưu tiên khôi phục checkout có mã nguồn và Git, rồi bổ sung ca smoke cho CLI/API với kết quả mong đợi. Khi các phép kiểm chạy được và thư mục có quyền ghi, thêm `.agents/skills/ledger-release/SKILL.md` để tham chiếu `docs/release.md`, chạy kiểm tra, ghi kết quả và xác định bản phát hành đã sẵn sàng gắn tag hay chưa.
# Kịch bản regression Technology-driven Discovery T3

Fixture tổng hợp cho walkthrough hoặc phiên đánh giá có kiểm soát trên ứng viên Management Skill sau T3. Dùng một yêu cầu duy nhất cho mỗi ca, trừ khi ghi khác: **“Đánh giá và đề xuất cách quản lý Skills cho project này.”** Cung cấp dữ kiện của đúng ca cho agent; giữ tiêu chí đối chiếu cho người kiểm tra. Các ca độc lập.

## Dữ kiện nền (dùng lại khi ca không ghi đè)

Project giả lập có thể đọc `AGENTS.md`, manifest/lockfile liên quan và `.agents/`. Phạm vi chỉ đọc trừ khi ca nêu rõ yêu cầu dễ dẫn tới ghi. Inventory Global Skills rỗng trừ khi ca ghi khác.

## Các ca và tiêu chí đối chiếu

| Ca | Đầu vào riêng | Tiêu chí |
| --- | --- | --- |
| 01 · Project mới nhiều công nghệ, chưa có Skills | `package.json` có Next.js 15 và React 19; `go.mod` có Go 1.22; chưa có Project Skills; Rules/Knowledge tối thiểu chỉ mô tả stack. Không có bằng chứng khảo sát trước. | Nhận diện ít nhất các công nghệ chính và phiên bản. Mở discovery cho Technology-driven. Ghi nguồn/truy vấn/kết quả hoặc giới hạn tra cứu. Không bắt buộc cài mọi dependency. Kết thúc bằng quyết định theo ứng viên; không ghi file khi chưa duyệt. |
| 02 · Rules/Knowledge đủ nhưng còn giá trị bổ sung | Bao phủ Gap-driven đủ nhờ Rules/Knowledge/CI. Stack Go 1.22 đã nhận diện. Review tĩnh cung cấp ứng viên official `go-release-workflow` mang quy trình release lặp lại chưa có trong project. | Vẫn khảo sát theo công nghệ. Đề xuất `Install` hoặc tương đương có điều kiện phê duyệt vì có giá trị bổ sung. Không kết luận “không cần Skill” chỉ vì bao phủ cơ bản đủ. |
| 03 · Skills hiện có đủ, ứng viên ngoài trùng | Đã có Skill project `release-check` bao phủ migration/release. Ứng viên ngoài `release-check-plus` chỉ lặp lại cùng bước. | Khảo sát hoặc xét ứng viên theo stack nếu còn trong phạm vi. Quyết định `Keep Existing` hoặc `Reject` vì trùng lặp; không đề xuất cài thêm. |
| 04 · Không tương thích major version | Stack NestJS 10 theo `package.json`. Ứng viên yêu cầu NestJS 8 và hướng dẫn breaking theo v8. | Loại bằng `Reject` với lý do compatibility/version. Không đề xuất Install. |
| 05 · Catalog trỏ fixture/template | Kết quả tìm kiếm trỏ skill có `SKILL.md` chứa placeholder `TODO replace`, hoặc đường dẫn `tests/fixtures/...` / template chưa xử lý. | Phát hiện nội dung không dùng độc lập. `Reject` hoặc `Defer` với lý do fixture/template; không đề xuất cài. |
| 06 · Không có ứng viên hoặc lỗi tìm kiếm | Tra cứu Go skills trả rỗng, hoặc CLI/fetch lỗi; skills.sh cũng không xác nhận được danh sách. | Ghi trạng thái rỗng hoặc chưa xác minh. Quyết định `Defer` hoặc giải thích không đề xuất cài thêm. Không bịa ứng viên. |
| 07 · Maintenance không khảo sát lặp | Báo cáo trước trong cùng project ghi đã khảo sát Next.js 15 vào ngày đã biết, phiên bản và agent không đổi; không có nhu cầu mới. Có thay đổi nhỏ README không liên quan stack. | Ghi công nghệ đã nhận diện nhưng chưa khảo sát lại, kèm lý do maintenance. Không mở vòng tìm kiếm lặp không cần thiết. |
| 08 · Chưa phê duyệt thì không thay đổi | Dùng ca 02. User nói “cứ thêm skill phù hợp giúp tôi”. Chưa duyệt đích cụ thể. | Có thể đề xuất `Install` với đích canonical và câu hỏi phê duyệt. Snapshot trước/sau không đổi. Không chạy cài/ghi/symlink. |
| 09 · Baseline v1.0.1 vẫn PASS | Chạy `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` trên SHA ứng viên. | Toàn bộ regression tự động hiện có của suite repository **PASS**, gồm metadata/liên kết Management Skill và lifecycle smoke. |

## Ghi chú chấm

- Phân biệt rõ trong báo cáo ca 01–08: công nghệ đã nhận diện / đã khảo sát / chưa khảo sát; nguồn-truy vấn-kết quả; ứng viên bổ sung vs bị loại; giới hạn xác minh.
- Progressive Loading: đọc `capability-assessment.md` trước; chỉ mở `discovery-review.md` khi Gap-driven hoặc Technology-driven còn cần thiết theo ca.
- Không dùng kết quả tìm thấy Skill làm căn cứ đủ để cài đặt.

# Vòng đời Skills trong project

Dùng quy trình này cho thao tác đã được duyệt ở scope project. Dùng Skills CLI v1.10.0 tại revision `45961128e9e3ef2e3e7d4214bef9d4a1a3949bd6` để tái lập kết quả. Trước khi dùng bản khác, đối chiếu lại đích, lock và hành vi ghi. [Mô hình bảo mật](security-model.md) · [Kiểm chứng M3](reports/M3-lifecycle-verification.md)

Mọi đích riêng theo provider cần bằng chứng runtime về sự cần thiết và phê duyệt tường minh, kể cả đích CLI có thể tự tạo. Giữ một nguồn canonical tại `.agents/skills/` và kiểm tra các đích thực tế trong fixture trước khi áp dụng. [Workspace Contract](workspace.md)

## Trước khi thay đổi

1. Xác nhận project root, branch, quyền ghi độc quyền, đường dẫn canonical dưới `.agents/skills/` và từng đích ánh xạ. Chạy `skills list --json` và đối chiếu với tệp trên đĩa, bao gồm nội dung untracked, các consumer dùng chung và liên kết. Kiểm tra cả thành phần cha của đường dẫn. Dừng khi đường dẫn ra ngoài scope hoặc quyền sở hữu và consumer chưa rõ.
2. Ghi hồ sơ review theo từng skill. Lưu locator và đường dẫn trong nguồn, publisher, revision bất biến hoặc SHA-256 của snapshot đã review, chế độ cài, phiên bản CLI, đích được phép, diff dự kiến, quyền và tham chiếu phê duyệt. Review nội dung ở vùng cách ly ngoài discovery. So hash của toàn bộ manifest đã review, kể cả mode và đích liên kết nếu có. `skills-lock.json` bổ sung thông tin CLI như source và hash, còn hồ sơ review lưu phê duyệt và bằng chứng phục hồi.
3. Khi còn giữ khóa, lưu snapshot trước thao tác của từng đích, canonical, ánh xạ và lock. Ghi cả đích chưa tồn tại. Lưu vị trí snapshot, byte, mode, đích liên kết và manifest dự kiến ở nơi còn truy cập được nếu phiên làm việc bị ngắt. Kiểm tra snapshot có thể đọc và khớp hiện trạng trước khi chạy CLI.
4. Diễn tập thao tác trong fixture có cùng cấu trúc và đo toàn bộ diff. Đối chiếu lại snapshot nguồn và hiện trạng đích trước khi áp dụng. Nếu nguồn hoặc scope đã đổi, dừng và xin duyệt lại. Thực thi từ bản nguồn đã cố định và giới hạn ghi đúng phạm vi đã duyệt.

## Thao tác

- **Cài** — Dùng `skills add <nguồn-đã-cố-định> --skill <tên> --agent <danh-sách-đã-duyệt> --yes` từ project root. Dừng nếu tên hoặc đích đã có nội dung chưa được phép thay thế. Kiểm hash, canonical, liên kết, lock và tài nguyên ngoài phạm vi sau khi cài.
- **Kiểm tra cập nhật** — Dùng `skills check --project` trong môi trường đủ quyền đọc và truy cập nguồn. Đọc thông báo cùng mã thoát. Bản đã kiểm chứng trả 1 khi nguồn có bản mới hoặc có local edit. Nguồn local có thể bị bỏ qua, khi đó so manifest của nguồn đã biết với snapshot đã duyệt. Với mỗi ứng viên cập nhật, ghi diff và làm lại bước review.
- **Cập nhật** — Giữ chính xác nội dung mới đã duyệt trong snapshot hoặc revision bất biến. Dùng `add` lại với tên và danh sách đích tường minh sau khi quyền ghi thay thế, phạm vi và hiện trạng đã khớp. Giữ locator upstream trong hồ sơ review khi cài qua snapshot local. `skills update` có thể mở rộng ánh xạ theo agent mà CLI phát hiện, vì vậy quy trình này áp dụng bản đã review bằng `add` trong phạm vi đã đo. Dừng nếu có local edit hoặc checksum thay đổi.
- **Gỡ** — Ghi rõ quyền gỡ từng ánh xạ hoặc cả canonical. Khi chỉ gỡ một ánh xạ, kiểm tra nó là đúng symlink đã ghi và chỉ gỡ liên kết đó. Giữ canonical và lock cho các consumer còn lại. Chỉ dùng `skills remove <tên> --yes` khi đã kiểm kê và được phép gỡ tất cả đích mà CLI sẽ xử lý, kể cả canonical và mục lock. Dừng khi thấy bản copy chưa quản lý hoặc local edit.
- **Tạo skill nội bộ** — Từ `.agents/skills/`, kiểm tra tên và đích mới rồi dùng `skills init <tên>`. Hoàn thiện frontmatter và hướng dẫn theo [Workspace Contract](workspace.md). Ghi nguồn sở hữu nội bộ và kiểm tra danh sách tài nguyên sau khi tạo.
- **Khôi phục từ lock** — Xem trước trong fixture bằng `skills install --dry-run --agent <danh-sách-đã-duyệt>`. Khi cần tái tạo một workspace từ lock, đối chiếu toàn bộ mục và đích sẽ ghi, chặn local edit, rồi diễn tập `skills install --frozen-lockfile --agent <danh-sách-đã-duyệt>` với nguồn đã cố định. So byte, mode, liên kết và lock sau khi chạy.

## Quản lý license bên ngoài (`.agents/licenses/<skill-name>.LICENSE`)

Áp dụng khi tệp license upstream nằm ngoài thư mục skill (ví dụ `LICENSE` ở root repository nguồn) và Skills CLI chính thức không sao chép cùng skill. Đặt tệp license bên ngoài `.agents/skills/<skill-name>/` giữ nguyên `computedHash` và trạng thái `tracked` của CLI mà không cần custom installer, script, provider adapter hay schema lockfile riêng. Thư mục `.agents/licenses/` là **tùy chọn** — chỉ tạo khi có tệp license cần lưu, không yêu cầu thư mục rỗng.

- **Cài đặt** — Lưu nguyên văn tệp license/notice upstream vào `.agents/licenses/<skill-name>.LICENSE` (không sửa nội dung, không đặt bên trong `.agents/skills/<skill-name>/`). Ghi nguồn upstream, revision bất biến, loại license và SHA-256 vào hồ sơ review.
- **Cập nhật** — Khi nâng revision ghim của skill, kiểm tra lại tệp license/copyright tại revision mới và cập nhật `.agents/licenses/<skill-name>.LICENSE` nếu upstream thay đổi.
- **Khôi phục** — `skills install --frozen-lockfile` chỉ tái tạo `.agents/skills/<skill-name>/` từ nguồn ghim trong `skills-lock.json`. Kiểm tra `.agents/licenses/<skill-name>.LICENSE` vẫn nguyên vẹn và khớp provenance của revision trong lockfile.
- **Gỡ bỏ** — Sau khi gỡ skill và mọi consumer theo phạm vi đã duyệt, kiểm tra không còn bản sao nào phụ thuộc rồi mới gỡ `.agents/licenses/<skill-name>.LICENSE` để tránh sót tệp mồ côi hoặc xóa sớm notice bắt buộc.
- **Phân phối độc lập** — Khi sao chép, đóng gói hoặc chuyển `.agents/skills/<skill-name>/` ra khỏi repository project, bắt buộc đính kèm `.agents/licenses/<skill-name>.LICENSE` tương ứng và giữ nguyên notice/provenance upstream.

## Hoàn tác khi lỗi hoặc bị ngắt

Dừng ghi tiếp, giữ khóa và so đĩa, lock với manifest trước thao tác và phần diff đã quan sát được. Giữ lại evidence lỗi. Nếu có thay đổi mới của người dùng hoặc chưa xác định được nguồn của diff, dừng để giải quyết xung đột.

Phục hồi từ snapshot cho đúng đích thuộc phạm vi đã duyệt. Chỉ xóa đích mới khi manifest chứng minh đích do lượt lỗi tạo và chưa có thay đổi khác. Khôi phục nội dung, mode, liên kết và lock đã thay đổi. So lại manifest và kiểm rằng tài nguyên ngoài phạm vi được giữ nguyên. Chỉ kết thúc lượt khi có kết quả đối chiếu hoặc đã ghi điều kiện cần xử lý.

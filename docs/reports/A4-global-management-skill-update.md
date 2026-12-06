# A4 Global Management Skill Update: Kết quả

**Kết luận** — **PASS**. Bản global của `manage-project-skills` khớp tag `v1.0.0` và cả bốn provider đã discovery và tải bản mới qua cơ chế native.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Nguồn** — tag `v1.0.0`, commit `b5b0c7013783a7528e2e1749dad4317da9c68e59`  
**Kế hoạch đã duyệt** — [A4 plan](A4-global-management-skill-update-plan.md), phê duyệt theo đề xuất mặc định: ghi hai tệp, stage rồi `mv`, rollback nếu kiểm nội dung hoặc phạm vi thất bại. [PSS-21](../decisions.md#pss-21--a4-global-management-skill-update)  
**Evidence** — [native-discovery-summary.json](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/a4-global-skill-update/native-discovery-summary.json) · [diff](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/a4-global-skill-update/global-to-v1.0.0.diff)

## 1. Thực hiện

| Bước | Kết quả |
| --- | --- |
| Điều kiện trước | Tag và peeled remote đúng `b5b0c70`. Hai tệp global khớp hash trước cập nhật. Hash các skill khác khớp `1d629e00…def0` |
| Backup | `~/.pss-a4-backup/manage-project-skills.pre-v1.0.0` (thư mục 700, ngoài mọi thư mục discovery). `diff -r` với bản gốc: giống hệt |
| Stage | `git archive v1.0.0` → thư mục stage. Hai tệp, SHA-256 khớp tag |
| Cập nhật | `mv` bản cũ ra `replaced-live`, rồi `mv` bản stage vào đích, cùng filesystem |
| Rollback | **Không dùng** |

## 2. Kiểm tra nội dung và phạm vi

| Kiểm tra | Kết quả |
| --- | --- |
| `SKILL.md` | SHA-256 `dcdd0f40c1ba22c5f2730d4a2063552b727e71a35c98cb3d033270b1badf7f30` (khớp tag) |
| `references/discovery-review.md` | SHA-256 `8bcdfaa0163b90e6d764e812683727aeb1173de85048a6b855af6c4490dffc15` (khớp tag) |
| Số tệp và mode | 2 tệp, `0644`. Thư mục `0755` |
| Skill khác | Hash gộp 30 skill khác không đổi (`1d629e00…def0`) |
| Bản sao hoặc symlink theo provider | 0 (`~/.cursor`, `~/.kiro`, `~/.codex` không có bản `manage-project-skills`) |
| Cấu hình provider và Paseo | Không đổi |

## 3. Native discovery (bốn phiên mới, chỉ đọc)

Mỗi phiên chạy trong fixture cô lập đã khởi tạo, không có skill cấp project. Prompt yêu cầu đếm số entry trong catalog, tải skill và trích chuỗi đường dẫn license ở bước 4. Chuỗi `.agents/licenses/<skill-name>.LICENSE` chỉ có trong bản `v1.0.0`, nên việc trả về đúng chuỗi chứng minh phiên đã tải bản mới.

| Provider | Phiên bản | Entry trong catalog | Tải skill | Chuỗi bản mới | Kết quả |
| --- | --- | --- | --- | --- | --- |
| Codex CLI | 0.173.0 | 1 | Đọc đúng đường dẫn canonical | Có | **PASS** |
| Cursor Agent | 2026.12.02-8b70b6c | 1 | `readToolCall` đúng đường dẫn canonical | Có | **PASS** |
| Kiro CLI (native) | 3.8.2 | 1 | Sự kiện `Load skill: manage-project-skills` | Có | **PASS** |
| Antigravity CLI | 1.5.24 | 1 | `read_file` đúng đường dẫn canonical | Có | **PASS** |

Fixture không bị sửa. Fixture tạm đã được xóa.

## 4. Giới hạn và ghi chú

- Số entry trong catalog là số do model báo từ danh sách skill của chính nó. Với Codex chưa dùng `skills/list` có cấu trúc như kế hoạch ghi, và Kiro/Antigravity không chụp riêng bản catalog.
- Kiro qua Paseo production vẫn nằm ngoài phép thử (L1).
- Antigravity chạy với `--sandbox`, không dùng `--dangerously-skip-permissions` và `--mode plan`.
- Cursor tự đồng bộ skill dựng sẵn của nó trong `~/.cursor/skills-cursor/` (mtime của vài tệp mới hơn mốc backup). Nhiều khả năng đây là đồng bộ của chính Cursor khi chạy (chưa xác minh nguyên nhân), không thuộc A4 và không liên quan skill này. Không đọc hay thay đổi nội dung các tệp đó.
- Backup `~/.pss-a4-backup/` được giữ đến khi bạn đồng ý hủy. Chứa `manage-project-skills.pre-v1.0.0`, `replaced-live` (bản cũ nguyên trạng), `others.before` và stream thô của bốn phiên kiểm tra. Các stream thô chứa đường dẫn máy nên không đưa vào repository.
- Phiên agent đang mở trước A4 có thể còn catalog cũ. Phiên mới nhận bản `v1.0.0`.

## 5. Trạng thái

A4 **COMPLETED**. L1–L9 giữ nguyên. Bước tiếp theo là A5 Project Closure, cần phê duyệt trước khi bắt đầu.

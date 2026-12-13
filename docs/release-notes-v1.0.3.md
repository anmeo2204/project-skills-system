# PSS v1.0.3 (bản nháp, chưa phát hành)

> Bản nháp chờ Release Authorization. Số phiên bản và SHA chưa chốt. Liên kết `blob/v1.0.3/...` chỉ hợp lệ sau khi tạo tag.

Giấy phép: [MIT](https://github.com/anmeo2204/project-skills-system/blob/v1.0.3/LICENSE).

## Có gì trong bản này

Bản Maintenance Mode sau `v1.0.2`. Gói Management Skill vẫn **3** tệp. Chỉ `references/capability-assessment.md` đổi nội dung. Không đổi `tools/`, Workspace Contract, Rules/Knowledge.

- **Quét công cụ và skill ngoài `.agents/`**: mục "Nhận diện công nghệ" đổi thành "Nhận diện công nghệ và công cụ". Tiểu mục mới quét chỉ đọc các nguồn sau: cấu hình riêng của agent (phân biệt tệp cầu nối với nội dung thật), rule cũ ở gốc, dấu vết công cụ trong project, CLI qua `command -v`, skill global có lọc theo dấu vết. Phát hiện được đối chiếu với `.agents/` và các tài liệu mà `AGENTS.md` dẫn tới, gắn nhãn kèm bằng chứng, rồi dừng chờ duyệt. [Đề xuất](reports/tool-external-skill-scan-proposal.md)
- Đã thử trên hai project thật (`viefone`, `golang-core`) và chỉnh hai vòng. [Kết quả](reports/tool-scan-phase2-results.md)

## Phiên bản

[Maintenance Policy](maintenance.md#versioning-và-phát-hành) xếp thay đổi tương thích có mở rộng khả năng vào **MINOR**, tức `v1.1.0`. Đề xuất gốc dự kiến `v1.0.3`. Người phát hành chốt số trong Release Authorization.

## Nâng cấp từ v1.0.2

1. So diff `references/capability-assessment.md` giữa `v1.0.2` và tag mới.
2. Cập nhật Global Skill chỉ sau phê duyệt riêng. Công cụ cập nhật Global phải ghim hash mới của cả 3 tệp.
3. Hành vi mới: lượt đánh giá có thể đọc `~/.kiro/skills`, `~/.agents/skills` và các thư mục cấu hình agent trong project. Lượt này vẫn chỉ đọc.

## Kết quả nghiệm thu

| Tệp | SHA-256 |
| --- | --- |
| `SKILL.md` | `f46face17b0100a2410ed15066e6420c58ef927ce98b7c0004dba21514cb714d` (không đổi) |
| `references/capability-assessment.md` | `b847b5700574f314e30a2c472ff57476fc375ff085190a8d9c165a37996b81f2` |
| `references/discovery-review.md` | `21480eaf1baa0eab0243cccac6bc67ce4870c54ed75c3607197c60053206158e` (không đổi) |

- Hồi quy tự động: `python3 -m unittest discover -s tests` 15/15 OK (Python 3.15.2, macOS).
- Thử thực địa chỉ đọc trên 2 project, một agent (Kiro IDE). Chưa đo trên agent khác.

## Giới hạn

Giữ L1–L9 và Soft Policy approval gate của `v1.0.2`. Heuristic quét có nhiễu và bỏ sót. Mới đo trên 2 project.

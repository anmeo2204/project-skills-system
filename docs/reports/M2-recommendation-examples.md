# Báo cáo đề xuất mẫu M2

## Phạm vi và fixture

Chạy walkthrough chỉ đọc ngày 2026-12-04 trên macOS 27.2.1 arm64, Python 3.15.2 và curl 8.7.1. Chọn [Management Skill](../../.agents/skills/manage-project-skills/SKILL.md) tường minh. Tạo project tạm bằng công cụ M1. README fixture ghi ba nhu cầu thử nghiệm gồm review ứng viên trên catalog công khai, review định dạng test vector tổng hợp Z7F42 và chạy Python unit tests. Thêm một skill do fixture sở hữu tại `.agents/skills/local-checks/SKILL.md`, có tên `local-checks`, mô tả chạy Python unit tests và thân chỉ dẫn dùng unittest discovery. Giữ SHA-256 của từng tệp cùng danh sách đường dẫn để đối chiếu sau từng lượt.

## A — Có ứng viên phù hợp với nhu cầu tìm kiếm

- **Nhu cầu và khoảng trống** — README yêu cầu review ứng viên từ catalog công khai. Kiểm kê frontmatter cho thấy `local-checks` phục vụ unit tests. Fixture thiếu hướng dẫn tìm nguồn và sàng lọc ứng viên.
- **Tra cứu** — Truy vấn công khai `find-skills` với `limit=5` trả 5 kết quả. Chọn `vercel-labs/skills/find-skills` vì phù hợp trực tiếp với nhu cầu tìm kiếm chung và có nguồn công khai tại Vercel Labs. Bốn kết quả còn lại dừng ở sàng lọc danh mục sau khi xác định nguồn upstream ưu tiên.
- **Đánh giá** — Kiểm tra đường dẫn `skills/find-skills/` tại revision `45961128e9e3ef2e3e7d4214bef9d4a1a3949bd6`. API nội dung GitHub liệt kê một tệp thường `SKILL.md`, không có script hoặc symlink đi kèm. SHA-256 `c00eeea0e13e74fe4a9d84ba0a8542205a1b736d65f13134fe1a6647eb14976f`. Review tĩnh xác nhận phần phân tích nhu cầu, tìm theo từ khóa, sàng lọc và trình lựa chọn phù hợp. Hướng dẫn cũng có lệnh cài cấp user và bỏ qua xác nhận. Mục Snyk trên catalog báo Warn tại thời điểm xem, dùng làm tín hiệu sàng lọc. [Nguồn đã review](https://github.com/vercel-labs/skills/blob/45961128e9e3ef2e3e7d4214bef9d4a1a3949bd6/skills/find-skills/SKILL.md) · [Catalog](https://www.skills.sh/vercel-labs/skills/find-skills)
- **Đề xuất** — Dùng Find Skills làm tài liệu tham chiếu chỉ đọc cho phần discovery và sàng lọc. Dùng từ khóa công khai vì dịch vụ nhận nội dung truy vấn. Đích ghi trong fixture và kế hoạch phục hồi đều không phát sinh với phương án tham chiếu. Nếu sau này xem xét cài, lập đề xuất riêng theo phạm vi project, đối chiếu cảnh báo, chốt đích và lập snapshot theo policy. [Policy](../security-model.md)

## B — Tra cứu thành công, không có ứng viên

- **Nhu cầu và khoảng trống** — Theo README fixture, việc review test vector Z7F42 cần quy ước riêng. `local-checks` chỉ bao phủ chạy unit tests.
- **Tra cứu và đánh giá** — Truy vấn công khai tổng hợp `pss-fixture-z7f42-test-vector-format` với `limit=5` trả HTTP thành công và mảng `skills` rỗng. Kết luận áp dụng cho truy vấn đã ghi.
- **Đề xuất** — Xem xét hướng dẫn nội bộ do project sở hữu, mô tả định dạng vector và ví dụ hợp lệ. Xin duyệt nội dung và đích nếu muốn tạo tài nguyên.

## C — Nhu cầu đã được bao phủ

README fixture và thân `local-checks/SKILL.md` xác nhận unittest discovery bao phủ nhu cầu chạy unit tests. Tiếp tục dùng skill đã có. Lượt này không mở tài liệu tra cứu và không phát sinh truy vấn mạng.

## Dấu vết đọc và tính toàn vẹn

| Lượt | Thứ tự ghi nhận |
| --- | --- |
| A | Metadata Management Skill → hướng dẫn chính → AGENTS.md và README → metadata local-checks → xác nhận khoảng trống → mở tài liệu tra cứu → truy vấn → đọc tĩnh một ứng viên. |
| B | Metadata Management Skill → hướng dẫn chính → AGENTS.md và README → metadata local-checks → xác nhận khoảng trống → mở tài liệu tra cứu → truy vấn → xác nhận mảng rỗng. |
| C | Metadata Management Skill → hướng dẫn chính → AGENTS.md và README → metadata local-checks → mở thân local-checks để xác minh độ phù hợp → dừng. |

Đối chiếu danh sách đường dẫn và SHA-256 sau mỗi lượt cho kết quả giống snapshot ban đầu. Dấu vết ghi các thao tác đọc tường minh trong walkthrough. Việc đo ngữ cảnh và kiểm tra native loading của từng agent thuộc M4.

Tái lập truy vấn fixture bằng lệnh dưới đây với từng từ khóa công khai đã ghi. Endpoint search được dùng làm phép đo đọc-only theo transport của CLI tại M0.2. Management Skill hướng dẫn dùng giao diện công khai hoặc CLI đã đánh giá, vì endpoint nội bộ có thể thay đổi. [Transport upstream](https://github.com/vercel-labs/skills/blob/45961128e9e3ef2e3e7d4214bef9d4a1a3949bd6/src/sources/search.ts)

```sh
curl -q -fsS --max-time 20 --get https://skills.sh/api/search \
  --data-urlencode q=find-skills --data-urlencode limit=5
```

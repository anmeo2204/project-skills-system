# Rules, Knowledge và bảo trì AGENTS.md

Quy trình M5 cho tài nguyên thuộc `.agents/rules/` và `.agents/knowledge/`. Giữ nội dung gốc tại `.agents/`. Không nhân bản Skill, Adapter hay Wrapper chỉ để đạt tiêu chí. [Workspace Contract](workspace.md) · [Kiến trúc](architecture.md)

## Định dạng tối thiểu

### Rule — `.agents/rules/<name>.md`

```markdown
# <name>

- Scope: <đường dẫn tương đối, glob hoặc loại công việc>
- Applies: <mô tả ngắn khi nào áp dụng>

<ràng buộc>
```

`Scope` và `Applies` dùng để kiểm kê và phát hiện chồng lấn cấu trúc. Xung đột ngữ nghĩa vẫn cần người có thẩm quyền xem xét.

### Knowledge — `.agents/knowledge/<name>.md`

```markdown
# <topic>

- Source: <locator nguồn chuẩn>
- Reviewed: <YYYY-MM-DD>

<nội dung>
```

`Source` và `Reviewed` dùng cho kiểm tra độ mới. Thiếu một trong hai khi độ mới ảnh hưởng đến task thì báo `incomplete`.

## Công cụ

Chạy bằng Python 3.9+ từ repository PSS trên project root đã tồn tại và thuộc phạm vi được phép.

```sh
python3 tools/rules_knowledge.py inventory /path/to/project
python3 tools/rules_knowledge.py conflicts /path/to/project
python3 tools/rules_knowledge.py freshness /path/to/project [--max-age-days 90]
python3 tools/rules_knowledge.py agents-check /path/to/project
python3 tools/rules_knowledge.py context /path/to/project
python3 tools/rules_knowledge.py init-rule /path/to/project <name>
python3 tools/rules_knowledge.py init-knowledge /path/to/project <name>
```

- **inventory** — Liệt kê Rules và Knowledge đọc được, kèm scope/topic, nguồn và ngày review khi có.
- **conflicts** — Báo chồng lấn scope hoặc trùng tên. Không sửa tệp. Kết quả `overlap` hoặc `duplicate` cần review.
- **freshness** — Đánh dấu `fresh`, `stale`, `incomplete` hoặc `unparsed` theo `Reviewed` và `Source`.
- **agents-check** — Kiểm tra root `AGENTS.md` có chỉ đường tới Rules, Knowledge và Skills. Chỉ báo cáo; không ghi đè.
- **context** — Ước lượng byte và token xấp xỉ cho điểm vào, metadata và thân tài nguyên theo lớp nạp dần.
- **init-rule / init-knowledge** — Tạo tệp từ mẫu khi chưa tồn tại. Từ chối ghi đè. Yêu cầu thư mục tài nguyên đã có.

Mọi lệnh đọc đều không đổi nội dung. Lệnh khởi tạo chỉ thêm tệp mới và giữ nguyên byte/mode hiện có.

## Luồng bảo trì

1. Xác nhận project root và quyền chỉ đọc hoặc ghi theo thao tác.
2. Chạy `inventory`, rồi `conflicts` và `freshness`. Xử lý trùng tên hoặc chồng lấn trước khi mở rộng nội dung.
3. Chạy `agents-check`. Nếu thiếu chỉ dẫn, đề xuất bổ sung tham chiếu tương đối; việc sửa `AGENTS.md` đã có cần review riêng theo [Workspace Contract](workspace.md).
4. Dùng `context` để giữ điểm vào ngắn và chỉ nạp thân Rule/Knowledge/Skill khi task cần.
5. Khi thêm tài nguyên mới đã duyệt, dùng `init-rule` hoặc `init-knowledge`, rồi hoàn thiện nội dung theo hợp đồng.

## Giới hạn

Phát hiện xung đột mang tính cấu trúc. Không suy diễn mâu thuẫn ngữ nghĩa tự động. Ngưỡng độ mới mặc định 90 ngày và có thể đổi theo dự án. Ước lượng token dùng khoảng 4 ký tự/token và chỉ phục vụ so sánh tương đối.

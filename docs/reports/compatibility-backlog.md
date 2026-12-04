# Compatibility Backlog

Phân loại sau khi người dùng chấp nhận [M4 Closure Report](M4-closure.md) tại `17c214b` theo [PSS-14](../decisions.md#pss-14--chấp-nhận-m4-conditional-go-và-ngoại-lệ-mở-m5). Cập nhật kết quả M6 tại [M6 Verification](M6-verification.md). Không đánh `PASS` khi chưa có bằng chứng. Không xây Adapter, Wrapper hoặc nhân bản Skill chỉ để đạt `PASS`.

## Required Verification Before Release — M6

| Mục | Trạng thái sau M6 | Ảnh hưởng thực tế | Ghi chú xác minh |
| --- | --- | --- | --- |
| Cursor Global Management Skill Distribution | NOT VERIFIED | Management Skill cấp user cho Cursor chưa được chứng minh từ `CURSOR_CONFIG_DIR` cô lập | Agent dò path user chuẩn ngoài fixture và không đọc đích thử. Không đánh PASS. |
| Cursor Native Skill Discovery | PARTIAL | Discovery thực tế dựa trên tìm tệp trong workspace; thiếu catalog/picker/Desktop | Pilot M6 glob `**/SKILL.md` trong fixture tìm đúng `pss-release-card` |
| Cursor Loading evidence qua ACP trong Pilot thực tế | PASS | Workflow ACP đọc thân skill, Rule, Knowledge và trả đúng thẻ | Paseo 0.18.1 + Cursor Agent `2026.12.02-8b70b6c` mode Ask |

## Deferred Compatibility Improvements

| Mục | Trạng thái | Workaround hoặc giới hạn đã xác minh |
| --- | --- | --- |
| Cursor Desktop và interactive Picker | Chưa đo trên Desktop 3.32.25 | Dùng CLI/ACP đã xác minh cho workflow |
| Antigravity interactive Picker | Selection `PARTIAL` từ M4 | Gọi slash bằng input văn bản hoặc catalog slash |
| Kiro nested CWD | Discovery `PARTIAL` tại thư mục service | Mở phiên tại Git root và trỏ tường minh tới `AGENTS.md` của service |

## Nguyên tắc xử lý

1. Required items chưa PASS phải xuất hiện trung thực tại Release Gate kèm ảnh hưởng thực tế.
2. Deferred items không được tự miễn nếu kết luận phát hành vẫn phụ thuộc chúng.
3. Mọi kết luận runtime ghi rõ agent, phiên bản, môi trường và cách kiểm tra.

# Workspace Contract

Root là thư mục project được chỉ định rõ. Cấu trúc tối thiểu gồm root `AGENTS.md`, `.agents/` và ba thư mục con `skills/`, `rules/`, `knowledge/`. Các thư mục tài nguyên có thể rỗng. Git chỉ theo dõi tệp, vì vậy có thể chạy lại Initialize sau khi checkout để bổ sung thư mục rỗng. Workspace được đọc qua đường dẫn tương đối từ project và hoạt động độc lập với Git, stack, Paseo và ánh xạ native.

## Điểm vào và hợp đồng tài nguyên

| Đường dẫn | Nội dung |
| --- | --- |
| `AGENTS.md` | Chỉ dẫn cấp project, ràng buộc luôn áp dụng và đường dẫn đọc theo nhu cầu. Dùng [mẫu](../templates/AGENTS.md) khi chưa có tệp. Khi đã có tệp, việc bổ sung tham chiếu cần được review riêng. |
| `.agents/skills/<name>/SKILL.md` | Theo Agent Skills Specification. YAML frontmatter có `name` khớp tên thư mục và `description` mô tả khi nào dùng. Đọc tên và mô tả để chọn, đọc thân khi dùng, rồi mở đúng tài liệu kèm theo khi cần. Trường tùy chọn `paths` giới hạn khi skill được surface theo tệp khớp; trên Cursor Agent CLI/ACP đã đo, skill có `paths` có thể **không** vào native catalog `<agent_skills>` dù vẫn nằm đúng dưới `.agents/skills/` ([paths discovery](reports/cursor-project-skills-paths-discovery.md)). |
| `.agents/rules/<name>.md` | Markdown ghi phạm vi áp dụng theo đường dẫn hoặc công việc, sau đó ghi ràng buộc. Dùng các dòng `Scope:` và `Applies:` để kiểm kê và phát hiện chồng lấn cấu trúc. Nếu có xung đột, báo các nguồn và phạm vi liên quan để người có thẩm quyền xử lý. |
| `.agents/knowledge/<name>.md` | Markdown ghi chủ đề, nội dung, nguồn chuẩn và thời điểm đối chiếu khi độ mới ảnh hưởng đến cách sử dụng. Dùng `Source:` và `Reviewed: YYYY-MM-DD` cho kiểm tra độ mới. Đọc theo chủ đề liên quan đến task. |
| `.agents/licenses/<skill-name>.LICENSE` *(tùy chọn)* | Lưu nguyên văn license/notice upstream khi tệp license nằm ngoài thư mục skill và Skills CLI không sao chép cùng skill. Không tạo thư mục rỗng bắt buộc và không do `tools/workspace.py` yêu cầu. Chi tiết lifecycle tại [Skill Lifecycle](skill-lifecycle.md#quản-lý-license-bên-ngoài-agentslicensesskill-namelicense). |

Giữ một bản nội dung chuẩn. Đối với tài nguyên do project soạn, ghi sở hữu và đường dẫn canonical. Đối với tài nguyên nhập, ghi thêm locator nguồn, đường dẫn trong nguồn, revision hoặc bản phát hành, hash của nội dung được review và công cụ/phiên bản áp dụng. Ghi đích ánh xạ nếu có, cùng tham chiếu đến quyền, phạm vi, trạng thái trước/sau và snapshot tương ứng. Dùng hồ sơ review văn bản trong project và tham chiếu dữ liệu upstream phù hợp. M3 sẽ xác minh thao tác lifecycle và phục hồi. [Kiến trúc](architecture.md) · [Policy](security-model.md) · [Đặc tả](reports/M0.3-M0.4-specifications.md)

Đặt Project Skills tại `.agents/skills/`. Bản sao, symlink hoặc ánh xạ theo provider chỉ được tạo khi có bằng chứng runtime về sự cần thiết và phê duyệt tường minh cho đích cụ thể. Ghi nhận và bảo toàn tài nguyên provider đã tồn tại trong lượt đánh giá. Mẫu thư mục legacy chỉ là dữ liệu kiểm kê.

Khi kiểm discovery với Grok Build CLI, ghi trạng thái `Project trusted` và nguồn `user` hay `project` từ `grok inspect`. Phép đo một lần tại mỗi cwd trên Grok `2.0.21 [unified]` (macOS 27.2.1 arm64) thấy skill project tại Git root PSS đã trusted. Tại fixture chưa trusted, cả hai skill thử đều vắng. Tại fixture đã trusted, `inspect` liệt kê cả skill có `paths:`, còn một probe Ask báo skill đó MISSING. [Kết quả đo Grok](provider-setup.md#grok-build-cli)

## Inspect và Initialize

Chạy bằng Python 3.9+ từ repository PSS. Cung cấp đường dẫn trực tiếp đến project root đã tồn tại và thuộc phạm vi được phép.

```sh
python3 tools/workspace.py inspect /path/to/project
python3 tools/workspace.py initialize /path/to/project
```

- **Inspect** phân loại các vị trí bắt buộc thành `present`, `missing`, `conflict` hoặc `blocked` nếu thư mục cha xung đột. Công cụ kiểm kê cấu trúc bắt buộc. Review nội dung và metadata từng tài nguyên thực hiện riêng theo hợp đồng.
- **Initialize** yêu cầu quyền khởi tạo project và quyền ghi độc quyền trong suốt thao tác. Công cụ kiểm tra toàn bộ vị trí bắt buộc trước khi tạo, giữ byte và mode của tệp hiện có, tạo thư mục còn thiếu và dùng mẫu cho `AGENTS.md` còn thiếu. Kết quả cho biết mỗi mục được tạo hay đã có.
- Công cụ báo lỗi khi đường dẫn root đi qua symlink hoặc một vị trí bắt buộc là symlink hay sai loại. Khi gặp lỗi I/O giữa chừng, có thể còn một phần cấu trúc mới. Kiểm tra phần đã tạo và chạy lại sau khi giải quyết lỗi. Quyền ghi độc quyền do người chạy điều phối với các tác nhân ghi vào project.

Kiểm kê nội dung Rules/Knowledge, phát hiện chồng lấn scope, độ mới, bảo trì `AGENTS.md` và ước lượng ngữ cảnh theo [Rules & Knowledge](rules-knowledge.md).

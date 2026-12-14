# Hướng dẫn sử dụng PSS

PSS giúp một project dùng chung Skills, Rules và Knowledge dưới `.agents/`, với `AGENTS.md` làm điểm vào. Không phụ thuộc một stack hay một agent cụ thể.

## Quick Start

Chuẩn bị Git và Python 3. Node.js và `npx` chỉ cần khi dùng Skills CLI. Từ thư mục chứa các project, lấy bộ công cụ tại tag đã phát hành:

```sh
git clone --branch v1.1.0 --single-branch https://github.com/anmeo2204/project-skills-system.git
pss_tool="$(pwd -P)/project-skills-system/tools/workspace.py"
```

## Cài nhanh trên project mới

```sh
git init my-project
project_root="$(cd my-project && pwd -P)"
python3 "$pss_tool" initialize "$project_root"
python3 "$pss_tool" inspect "$project_root"
```

Lần `inspect` cuối phải báo `present` cho cả năm mục. Công cụ tạo `AGENTS.md` từ mẫu nếu chưa có và chuẩn bị `.agents/` với ba thư mục Skills, Rules và Knowledge.

## Áp dụng trên project đã tồn tại

Mở Git root, xem `git status --short` và đọc `AGENTS.md`, `.agents/` hiện có. Giữ riêng thay đổi đang làm để dễ review. Chạy `inspect` trước bước ghi:

```sh
project_root="$(pwd -P)"
python3 "$pss_tool" inspect "$project_root"
```

Nếu có `conflict` hoặc `blocked`, xử lý đường dẫn xung đột trước khi tiếp tục. Khi đã duyệt phạm vi, chạy `python3 "$pss_tool" initialize "$project_root"` để bổ sung phần thiếu. Đọc lại `AGENTS.md`, kiểm tra bằng `inspect` và review `git status --short` cùng diff trước khi bàn giao.

## Thêm Rule hoặc Knowledge

```sh
python3 /path/to/project-skills-system/tools/rules_knowledge.py init-rule /path/to/project <name>
python3 /path/to/project-skills-system/tools/rules_knowledge.py init-knowledge /path/to/project <name>
```

Hoàn thiện `Scope`/`Applies` cho Rule và `Source`/`Reviewed` cho Knowledge. Kiểm tra:

```sh
python3 .../tools/rules_knowledge.py inventory /path/to/project
python3 .../tools/rules_knowledge.py conflicts /path/to/project
python3 .../tools/rules_knowledge.py freshness /path/to/project
python3 .../tools/rules_knowledge.py agents-check /path/to/project
python3 .../tools/rules_knowledge.py context /path/to/project
```

Chi tiết định dạng: [Rules & Knowledge](rules-knowledge.md).

## Skills

- Dùng [Management Skill](../.agents/skills/manage-project-skills/SKILL.md) để đánh giá năng lực của project trong một lượt. Bản trong repository xem xét Global Skills, Project Skills, Rules, Knowledge và công cụ hiện có; kết hợp Gap-driven với Technology-driven Discovery theo stack; rồi báo mức bao phủ, khoảng trống, kết quả khảo sát công nghệ và lý do giữ hoặc bổ sung tài nguyên. Pha đánh giá chỉ đề xuất rồi dừng. Chỉ áp dụng ở **lượt tiếp theo** sau khi phê duyệt tường minh từng thao tác và đường dẫn đích (ví dụ tạo `.agents/skills/<name>/SKILL.md`). Câu chung như “cứ thêm skill phù hợp” không đủ. Xem cách dùng bản global đã xác minh hoặc bản cấp project trong [Provider setup](provider-setup.md#bước-chung-cho-mọi-provider).
- Từ Git root của project, kiểm kê bằng `npx skills@1.10.0 list --json`. Để cài, chọn nguồn đã review và revision đã ghim, rồi chạy lệnh cài theo [Skill Lifecycle](skill-lifecycle.md#thao-tác) sau khi được duyệt. Cập nhật, gỡ và phục hồi theo cùng quy trình. Sau mỗi thay đổi, đối chiếu nội dung canonical, ánh xạ và lockfile nếu có.
- Giữ một nguồn nội dung dưới `.agents/skills/`. Đích riêng theo provider cần bằng chứng runtime về sự cần thiết và phê duyệt tường minh. [Workspace Contract](workspace.md)
- Nếu skill cài từ ngoài có tệp license ở root repo upstream mà Skills CLI không tự sao chép, lưu nguyên văn tại `.agents/licenses/<skill-name>.LICENSE` (tùy chọn, tạo khi cần) và đính kèm tệp này khi phân phối skill độc lập. Xem [Skill Lifecycle](skill-lifecycle.md).

## Làm việc với agent

1. Mở Git root bằng agent đã cấu hình, ví dụ Codex, Grok Build CLI, Kiro CLI hoặc Antigravity CLI. Với Kiro, dùng Git root cả khi làm việc ở service con và chỉ rõ `AGENTS.md` của service.
2. Giao task cho agent bắt đầu bằng `AGENTS.md`. Với task thử, yêu cầu agent cho biết skill nào phù hợp và đường dẫn nguồn của skill. Nạp metadata trước, đọc thân tài nguyên khi task cần.
3. Nếu agent thiếu skill, đối chiếu đường dẫn và cách xác minh trong hướng dẫn cho [Codex](provider-setup.md#codex), [Grok Build CLI](provider-setup.md#grok-build-cli), [Kiro](provider-setup.md#kiro) hoặc [Antigravity](provider-setup.md#antigravity).

### Direct Agent trong Paseo

Từ Git root, dùng phiên trực tiếp với provider đã cấu hình. Ví dụ bên dưới giao việc kiểm kê chỉ đọc qua CLI Paseo với Codex:

```sh
paseo run --cwd "$(pwd -P)" --provider codex \
  'Đọc AGENTS.md, kiểm kê Skills phù hợp với project và báo cáo. Chỉ đọc.'
```

Khi giao việc ghi, nêu rõ phạm vi, cách xác minh và điểm dừng. Các lượt bảo trì PSS phải theo [Maintenance Policy](maintenance.md). Kiro qua Paseo dùng ACP V3 và tự tìm skill trong `.agents/` ([Provider setup](provider-setup.md#kiro)).

Với Grok, chọn provider `grok` và đúng workspace Git root. Dùng mode Ask cho probe chỉ đọc. Khi xác minh skill project, chạy `grok inspect` tại cùng root để kiểm trạng thái trust và nhãn nguồn `project`. Trên fixture đã trusted ngày 2026-12-14, `inspect` liệt kê cả skill có `paths:`, còn một probe Ask báo skill đó MISSING. [Thiết lập Grok và kết quả đo](provider-setup.md#grok-build-cli)

## Gỡ và di chuyển

- Gỡ skill project bằng quy trình lifecycle hoặc xóa thư mục skill canonical khi đã được phép.
- Sao chép cả `AGENTS.md` và `.agents/` sang máy khác. Chạy lại `inspect`/`inventory` để đối chiếu.

## Giới hạn đã biết

Xem [L1–L9 đã được chấp nhận](reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9) và [Compatibility Backlog](reports/compatibility-backlog.md).

- Cursor **Native Discovery** (G06): PASS cho project skill **không** có `paths` trong catalog session (không gộp Desktop/Picker). Skill project có `paths:` có thể **ABSENT** khỏi `<agent_skills>` trên Cursor Agent CLI/ACP đã đo dù file vẫn đúng dưới `.agents/skills/` ([paths discovery](reports/cursor-project-skills-paths-discovery.md)).
- Cursor **Global** Management Skill (G05): PASS qua ALT-3 controlled verification tại `~/.cursor/skills/` với runtime đã auth; isolated `HOME` không tách macOS Keychain ([auth analysis](reports/UAT-01-g05-auth-analysis.md)).
- Desktop/Picker tương tác và Kiro nested CWD: deferred / workaround.

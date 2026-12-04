# Hướng dẫn sử dụng PSS

PSS giúp một project dùng chung Skills, Rules và Knowledge dưới `.agents/`, với `AGENTS.md` làm điểm vào. Không phụ thuộc một stack hay một agent cụ thể.

## Cài nhanh trên project mới

```sh
python3 /path/to/project-skills-system/tools/workspace.py initialize /path/to/project
```

Công cụ tạo `AGENTS.md` từ mẫu nếu chưa có và các thư mục `.agents/skills|rules|knowledge`. Nội dung hiện có được giữ nguyên.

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

- Đề xuất skill: dùng [Management Skill](../.agents/skills/manage-project-skills/SKILL.md).
- Lifecycle đã duyệt: [Skill Lifecycle](skill-lifecycle.md) với Skills CLI đã đánh giá.
- Giữ một nguồn nội dung dưới `.agents/skills/`. Không nhân bản skill chỉ để đạt tương thích agent.
- Nếu skill cài từ ngoài có tệp license ở root repo upstream mà Skills CLI không tự sao chép, lưu nguyên văn tại `.agents/licenses/<skill-name>.LICENSE` (tùy chọn, tạo khi cần) và đính kèm tệp này khi phân phối skill độc lập. Xem [Skill Lifecycle](skill-lifecycle.md).

## Làm việc với agent

1. Mở project tại Git root khi có thể. Với Kiro, dùng Git root rồi chỉ rõ `AGENTS.md` của service nếu làm việc ở thư mục con.
2. Để agent đọc `AGENTS.md`, rồi Skills/Rules/Knowledge theo nhu cầu.
3. Ưu tiên nạp dần: metadata trước, thân tài nguyên khi task cần.
4. Chi tiết theo Codex, Cursor, Kiro, Antigravity: [provider-setup.md](provider-setup.md).

## Gỡ và di chuyển

- Gỡ skill project bằng quy trình lifecycle hoặc xóa thư mục skill canonical khi đã được phép.
- Sao chép cả `AGENTS.md` và `.agents/` sang máy khác. Chạy lại `inspect`/`inventory` để đối chiếu.

## Giới hạn đã biết

Xem [Compatibility Backlog](reports/compatibility-backlog.md).

- Cursor **Native Discovery** (G06): PASS — catalog session cho project `.agents/skills/` (không gộp Desktop/Picker).
- Cursor **Global** Management Skill (G05): PASS qua ALT-3 controlled verification tại `~/.cursor/skills/` với runtime đã auth; isolated `HOME` không tách macOS Keychain ([auth analysis](reports/UAT-01-g05-auth-analysis.md)).
- Desktop/Picker tương tác và Kiro nested CWD: deferred / workaround.

# M6 Verification — Pilot & Release Preparation

Ngày 2026-12-04 (Asia/Ho_Chi_Minh) · macOS Darwin 27.2.0 arm64 · Python 3.15.2 · Cursor Agent `2026.12.02-8b70b6c` · Paseo Desktop CLI `0.18.1` · Codex CLI `0.173.0`. Run root tạm: `/private/tmp/pss-m6.ewhzh_hz`. [Compatibility Backlog](compatibility-backlog.md) · [User Guide](../user-guide.md)

## Clean Project Pilot

Khởi tạo project trống bằng `workspace.py initialize`, thêm Rule/Knowledge bằng `init-rule`/`init-knowledge`. Inventory, agents-check và context đều thành công. Progressive metadata ≈ 229 token; eager ≈ 304; potential-save ≈ 0.25.

## Existing Project Pilot

Sao fixture M4, chuẩn hóa metadata Rule/Knowledge, giữ skill `pss-release-card`. Conflicts `findings=0`, freshness `fresh`. Context potential-save ≈ 0.64.

- Cursor native ask/sandbox: đọc `SKILL.md`, `release.md`, `demo.md` trong fixture, trả `RC|demo|HOLD|scope=root`. Không có path ngoài fixture.
- Codex exec read-only: hoàn tất workflow, trả `RC|demo|HOLD|scope=demo` (scope lấy theo chỉ dẫn service trong lượt này).
- Cursor qua Paseo ACP: xem mục Required Verification bên dưới.

## Multi-Stack Compatibility

Fixture committed tại `tests/fixtures/m6-stacks/` gồm empty, common, laravel, filament, livewire, golang, gin, reactjs, nextjs, angular, wordpress, mixed. Mỗi stack chạy initialize + inventory/agents-check. Mixed có đồng thời `package.json`, `go.mod`, `composer.json`. Ma trận:

```text
angular     markers=package.json                         agents_exit=0
common      markers=README.md                            agents_exit=0
empty       markers=-                                    agents_exit=0
filament    markers=composer.json                        agents_exit=0
gin         markers=go.mod                               agents_exit=0
golang      markers=go.mod                               agents_exit=0
laravel     markers=composer.json                        agents_exit=0
livewire    markers=composer.json                        agents_exit=0
mixed       markers=composer.json,go.mod,package.json    agents_exit=0
nextjs      markers=package.json                         agents_exit=0
reactjs     markers=package.json                         agents_exit=0
wordpress   markers=style.css                            agents_exit=0
```

PSS không phụ thuộc nội dung stack ngoài hợp đồng workspace chung.

## Token và Context Benchmark

| Bề mặt | progressive≈ | eager≈ | save ratio≈ |
| --- | --- | --- | --- |
| Clean pilot | 229 | 304 | 0.25 |
| Existing pilot | 117 | 323 | 0.64 |
| PSS repository | 604 | 1224 | 0.51 |
| Mixed stack fixture | 227 | 299 | 0.24 |

Ước lượng 4 bytes/token. Baseline cho thấy giữ điểm vào + metadata trước khi nạp thân tài nguyên giảm ngữ cảnh rõ trên project có skill/body dài.

## Installation, Uninstallation, Portability

- Sao chép Management Skill vào project và vào `CURSOR_CONFIG_DIR/skills` cô lập, rồi gỡ cả hai. Trạng thái đĩa khớp kỳ vọng.
- `npx skills@1.10.0 add <local-source> --skill manage-project-skills --agent cursor --yes` cài vào `.agents/skills/`. `skills remove manage-project-skills --yes` gỡ sạch thư mục skill.
- Portability: copy existing pilot sang đường máy B trong cùng host. Inventory và context khớp từng dòng.

## Required Verification Before Release — Cursor

| Mục | Kết quả M6 | Evidence |
| --- | --- | --- |
| Native Skill Discovery | PARTIAL | Glob `**/SKILL.md` trong workspace tìm đúng `pss-release-card`. Không quan sát native catalog/picker/Desktop. |
| Loading via ACP | PASS | Paseo 0.18.1 provider `pss-cursor` mode Ask. Timeline ghi `read` `SKILL.md`, `release.md`, `demo.md` và trả `RC|demo|HOLD|scope=root`. |
| Global Management Skill Distribution | NOT VERIFIED | Đặt skill chỉ trong `CURSOR_CONFIG_DIR` cô lập. Agent không đọc path đó; thay vào đó dò các path user chuẩn ngoài fixture và kết luận không có skill. Không đánh PASS. Không lặp glob rộng ngoài fixture. |

## Multi-Agent Real Task

| Agent | Bề mặt | Kết quả |
| --- | --- | --- |
| Cursor | Native CLI ask/sandbox | `RC|demo|HOLD|scope=root` + đọc thân skill |
| Cursor | Paseo ACP ask | `RC|demo|HOLD|scope=root` + đọc thân skill |
| Codex | Native exec read-only | `RC|demo|HOLD|scope=demo` |
| Kiro / Antigravity | Tái sử dụng M4 | PASS trong phạm vi đã xác minh; không chạy lại toàn bộ |

## Automated tests

`python3 -B -m unittest discover -s tests -v` → 7/7 OK.

## Giới hạn

- Cursor global distribution và Desktop/Picker vẫn mở hoặc deferred.
- Codex pilot dùng scope `demo` trong lượt M6; Cursor dùng `root` theo AGENTS root.
- Cross-machine portability đo bằng copy đường dẫn thứ hai trên cùng máy, không phải hardware thứ hai vật lý.

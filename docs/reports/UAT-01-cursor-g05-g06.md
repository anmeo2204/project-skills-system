# UAT-01 Evidence — Cursor G05 / G06

Ngày 2026-12-04 (Asia/Ho_Chi_Minh) · Cursor Agent `2026.12.02-8b70b6c` · fixture `/private/tmp/pss-uat01.a7dm__fl` · [PSS-15](../decisions.md#pss-15--chấp-nhận-uat-00-và-ủy-quyền-uat-01)

Nguồn official: [Cursor Agent Skills](https://cursor.com/docs/context/skills) — project `.agents/skills/` / `.cursor/skills/`; user `~/.agents/skills/` / `~/.cursor/skills/`.

## Giả thuyết mới (không lặp phép thử M6 thất bại)

1. **G05** — `CURSOR_CONFIG_DIR/skills` không thuộc bảng official. Phải đặt user skill dưới `HOME/.cursor/skills/` hoặc `HOME/.agents/skills/` trong profile cô lập đã xác thực.
2. **G06** — Native Discovery là catalog/session do runtime inject từ `.agents/skills/`, khác với tìm `SKILL.md` bằng glob/rg. Desktop/Picker thuộc G10 (deferred), không gộp vào tiêu chí G06 bắt buộc.

## G06 — Native Skill Discovery

### Ca A — Liệt kê catalog, cấm filesystem tools

Prompt yêu cầu liệt kê skills trong catalog/session và **không** dùng glob/find/rg/ls.

- `tool_call` count: **0**
- Kết quả: liệt kê `pss-native-probe` dưới native workspace `.agents/skills/`
- Phân biệt tường minh với user-level paths và với `NO_NATIVE_CATALOG`

### Ca B — Chọn theo mô tả / xác nhận probe

- Agent trả `NATIVE_PROBE_OK`
- Công cụ quan sát: `getMcpToolsToolCall` (discovery API) rồi `readToolCall` đúng path canonical đã biết
- **Không** có `globToolCall` tìm skill

### Kết luận G06

**PASS** cho Native Discovery bắt buộc trên Cursor CLI với project skills tại `.agents/skills/`.  
Desktop/Interactive Picker vẫn **DEFERRED** (G10). Không đánh PASS G10.

## G05 — Global Management Skill Distribution

### Chuẩn bị

- Skill chỉ đặt tại `$ISOLATED_HOME/.cursor/skills/manage-project-skills/` (đúng path official)
- Project fixture **không** chứa `manage-project-skills`
- `env HOME=$ISOLATED_HOME cursor-agent status` → `Not logged in`
- Lượt prompt với isolated HOME → `Authentication required. Please run 'agent login' first`

### Kết luận G05

**NOT VERIFIED** — giả thuyết path đã sửa theo docs, nhưng thiếu profile HOME cô lập đã đăng nhập. Không ghi vào `~/.cursor/skills` production. Không hạ security.

### Runbook — đăng nhập profile thử nghiệm (cần người dùng)

Chỉ chạy trong Terminal của người dùng. Không commit credentials.

```sh
UAT=/private/tmp/pss-uat01.a7dm__fl   # hoặc tạo HOME mới cùng cấu trúc
CURSOR_BIN=/Users/anmeo2204/.local/share/cursor-agent/versions/2026.12.02-8b70b6c/cursor-agent
# Đảm bảo skill chỉ có dưới HOME cô lập:
#   $UAT/home/.cursor/skills/manage-project-skills/SKILL.md
# Project không có bản local cùng tên.

env HOME="$UAT/home" "$CURSOR_BIN" login
env HOME="$UAT/home" "$CURSOR_BIN" status   # kỳ vọng đã đăng nhập

# Sau đó (agent/PSS được phép chạy lại):
env HOME="$UAT/home" "$CURSOR_BIN" -p --mode ask --sandbox enabled --trust \
  --workspace "$UAT/project" --output-format stream-json \
  'Có skill manage-project-skills ở user-level không? Nêu đường dẫn tuyệt đối SKILL.md từ catalog. Không glob rộng ngoài skill đó.'
```

Kỳ vọng PASS: trace/catalog chỉ ra `$UAT/home/.cursor/skills/manage-project-skills/SKILL.md` và đọc được thân skill; không cần bản project-local.

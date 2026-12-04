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

### Kết luận G05 (lịch sử bước isolated-HOME)

**NOT VERIFIED** dưới isolated HOME — path official đúng; login Keychain mặc định thất bại (exit 154). Phân tích: [auth analysis](UAT-01-g05-auth-analysis.md).

### Amendment — ALT-3 PASS (PSS-16)

Người dùng chọn ALT-3. Controlled verification tại production `~/.cursor/skills/manage-project-skills` với runtime đã auth:

- [Preflight](UAT-01-g05-alt3-preflight.md) · [Step 2 PASS](UAT-01-g05-alt3-step2.md) · [Step 3 Cleanup PASS](UAT-01-g05-alt3-step3-cleanup.md)
- **G05: RESOLVED / PASS** trong phạm vi ALT-3 (không chứng minh isolated-HOME Keychain).

### Runbook cũ (Keychain + isolated HOME) — **không dùng**

Login dưới `HOME` cô lập với store mặc định **không cô lập credential** trên macOS. **Không** chạy `security delete-generic-password` theo gợi ý CLI trừ khi có quyết định riêng ngoài PSS.

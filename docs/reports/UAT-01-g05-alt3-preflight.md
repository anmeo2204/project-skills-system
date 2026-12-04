# UAT-01 G05 ALT-3 — Preflight & Exact Change Plan

**Trạng thái** — `AWAITING_APPROVAL` trước khi ghi user-scope  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Ủy quyền** — Thông điệp “PSS — G05 ALT-3 Controlled Global Skill Verification”; phân tích auth tại [UAT-01-g05-auth-analysis.md](UAT-01-g05-auth-analysis.md) (`21faeae`)  
**Baseline repo** — `21faeae` (hoặc tip `main` khi commit báo cáo này)

**Chưa ghi** vào `~/.cursor/skills/`. Dừng sau báo cáo này.

## Preflight

### Runtime

| Mục | Kết quả |
| --- | --- |
| Binary | `/Users/[redacted]/.local/share/cursor-agent/versions/2026.12.02-8b70b6c/cursor-agent` · version `2026.12.02-8b70b6c` |
| Auth | `status --format json`: `isAuthenticated: true`, `status: authenticated` (không đọc/trích token; không đụng Keychain) |
| Auth store | Không gọi `security`; không đọc `auth.json` |

### Đường dẫn user-scope (official)

| Path | Trạng thái |
| --- | --- |
| `~/.cursor/skills/` | Tồn tại · directory thường · mode `0755` · writable · **không** phải symlink |
| `~/.agents/skills/` | Tồn tại (nhiều skill khác tên) — **không** dùng làm đích ALT-3 |

Đích ALT-3 chỉ: **`~/.cursor/skills/manage-project-skills/`** (khớp docs Cursor user-level).

### Conflict check — tên `manage-project-skills`

| Path | Kết quả |
| --- | --- |
| `~/.cursor/skills/manage-project-skills` | **FREE** |
| `~/.agents/skills/manage-project-skills` | **FREE** |
| `~/.cursor/skills-cursor/manage-project-skills` | **FREE** |
| `~/.claude/skills/manage-project-skills` | **FREE** |
| `~/.codex/skills/manage-project-skills` | **FREE** |

Hiện có trong `~/.cursor/skills/`: chỉ `orca-computer-use` → symlink tới `../../.agents/skills/orca-computer-use` (**giữ nguyên**, không đụng).

### Nguồn PSS đã review

| Mục | Giá trị |
| --- | --- |
| Canonical source | `project-skills-system/.agents/skills/manage-project-skills/` |
| Symlink trong nguồn | Không |
| Files | `SKILL.md` (1994 B, SHA-256 `0b551e30b4cb1f13d6b50746685a02cd07ebb2aebe27b680b68892067728eb93`) |
| | `references/discovery-review.md` (3158 B) |

### Fixture dự kiến (chỉ dưới `/private/tmp`, không phải user-scope)

Hai project fixtures **không** chứa `manage-project-skills` local:

- `/private/tmp/pss-g05-alt3.<id>/project-a`
- `/private/tmp/pss-g05-alt3.<id>/project-b`

Mỗi cái: `workspace.py initialize` + git init tối thiểu; không cài Management Skill project-scope.

## Exact Change Plan (chờ phê duyệt)

### Thao tác ghi duy nhất vào user-scope

1. **Tạo directory** (mới):  
   `/Users/[redacted]/.cursor/skills/manage-project-skills/`  
   `/Users/[redacted]/.cursor/skills/manage-project-skills/references/`
2. **Copy file** (byte-for-byte từ nguồn repo, **không** symlink, **không** ghi đè path đã có):  
   - `.../manage-project-skills/SKILL.md`  
   - `.../manage-project-skills/references/discovery-review.md`
3. **Không** sửa: `orca-computer-use`, Keychain, auth, hooks, mcp, cli-config, Paseo, `~/.agents/skills/*`.
4. **Không** tạo `manage-project-skills` trong fixture projects.

### Verification plan (sau khi được duyệt ghi — Step 2)

Dùng Cursor binary trên, HOME production (auth sẵn), sandbox/ask như UAT-01:

1. **Catalog native** — liệt kê user-level skills; cấm glob/rg/find rộng; kỳ vọng thấy `manage-project-skills` từ user scope.  
2. **Selection + loading** — yêu cầu dùng Management Skill; kỳ vọng `read`/`catalog` tới đúng  
   `/Users/[redacted]/.cursor/skills/manage-project-skills/SKILL.md` (khớp SHA).  
3. **Execution** — chạy inventory/đề xuất trên `project-a` (chỉ đọc fixture).  
4. **Reuse** — lặp catalog/selection trên `project-b` (cùng user skill, không bản local).  
5. Không đánh PASS nếu chỉ dựa trên filesystem discover.

### Rollback / Cleanup plan (Step 3 — chỉ sau phê duyệt cleanup)

**Chỉ gỡ tài nguyên do lượt này tạo:**

| Mục | Hành động |
| --- | --- |
| `/Users/[redacted]/.cursor/skills/manage-project-skills/` (cả cây) | `rm -rf` **chỉ** directory này |
| `/private/tmp/pss-g05-alt3.*/` | Xóa toàn bộ fixture run |
| `orca-computer-use` và mọi skill/path khác | **Không đụng** |

Trước cleanup: so lại listing `~/.cursor/skills/` — chỉ được xóa `manage-project-skills` nếu vẫn là directory copy (không symlink lạ).

## Rủi ro còn lại

- Ghi tạm vào user-scope production path (đã được ALT-3 ủy quyền có điều kiện).  
- Model có thể vẫn gọi tool ngoài ý muốn — giữ ask/sandbox và prompt cấm glob rộng.  
- Cleanup phải được người dùng duyệt trước khi xóa.

## Quyết định cần từ người dùng

Phê duyệt **Exact Change Plan** (copy 2 file + 2 directory vào `~/.cursor/skills/manage-project-skills/`) để mở Step 2, hoặc yêu cầu chỉnh sửa plan.

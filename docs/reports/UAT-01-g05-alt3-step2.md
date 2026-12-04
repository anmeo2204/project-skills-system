# UAT-01 G05 ALT-3 — Step 2 Controlled Verification

**Kết luận verification** — **PASS**  
**Cleanup** — chưa thực hiện; chờ phê duyệt Step 3  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh) · Cursor Agent `2026.12.02-8b70b6c` · [PSS-16](../decisions.md#pss-16--g05-alt-3-controlled-user-scope-verification)  
**Preflight đã duyệt** — [UAT-01-g05-alt3-preflight.md](UAT-01-g05-alt3-preflight.md) @ `1106850`

## Revalidate trước ghi

| Mục | Kết quả |
| --- | --- |
| Auth | `isAuthenticated: true` (không đọc token) |
| `~/.cursor/skills/` | Directory writable, không symlink |
| Conflict `manage-project-skills` | FREE trước ghi |
| `orca-computer-use` | Symlink còn nguyên trước/sau |

## Copy + integrity

| File | SHA-256 (source = destination) |
| --- | --- |
| `SKILL.md` | `0b551e30b4cb1f13d6b50746685a02cd07ebb2aebe27b680b68892067728eb93` |
| `references/discovery-review.md` | `25a90b7e641cd13df7752d4827c159df8522131e34e53101e4cb64631d55df46` |

Byte-for-byte match: **OK**. Ownership: uid 501 / mode dirs `0755`, files `0644`.

**Tài nguyên tạo (user-scope):**

```text
/Users/[redacted]/.cursor/skills/manage-project-skills/
/Users/[redacted]/.cursor/skills/manage-project-skills/SKILL.md
/Users/[redacted]/.cursor/skills/manage-project-skills/references/
/Users/[redacted]/.cursor/skills/manage-project-skills/references/discovery-review.md
```

## Fixture run directory (exact — không wildcard)

```text
/private/tmp/pss-g05-alt3.lwsby3a2
```

- `.../project-a` và `.../project-b`: workspace initialized, **không** có `.agents/skills/manage-project-skills`
- Logs: `.../logs/v1-catalog-a.stream.jsonl`, `v2-load-a.stream.jsonl`, `v3-exec-a.stream.jsonl`, `v4-reuse-b.stream.jsonl`

## Production controls

| Mục | Hành động |
| --- | --- |
| hooks.json / mcp.json | Có trên máy; **không** sửa. Verification dùng `--mode ask --sandbox enabled` |
| Keychain / login | Không logout/login; không `security` |
| Auth files | Không `readToolCall` tới `auth.json` (chuỗi chỉ xuất hiện trong prompt V2) |

## Verification results

| Ca | Kết quả | Evidence |
| --- | --- | --- |
| Native user-scope catalog | **PASS** | V1: `tool_calls=0`, `globToolCall=false`, marker `USER_SCOPE_MANAGE_PROJECT_SKILLS` |
| Selection + canonical load | **PASS** | V2: `readToolCall` duy nhất tới `/Users/[redacted]/.cursor/skills/manage-project-skills/SKILL.md`; `globToolCall=false` |
| Execution trên project-a | **PASS** | V3: dùng user-level skill; kiểm kê fixture = 0 skill local; xác nhận không có project-local `manage-project-skills`. Glob chỉ trong fixture |
| Cross-project reuse project-b | **PASS** | V4: lại đọc đúng path user-scope; không path project-local skill |
| Không PASS chỉ bằng filesystem discovery | **OK** | Catalog V1 không dùng tool; load dùng read path từ catalog |

## Preservation sau Step 2

- `~/.cursor/skills/` chỉ còn `manage-project-skills/` (mới) + `orca-computer-use` symlink (cũ)  
- SHA destination không đổi sau verification  
- hooks.json size 392, mcp.json size 23 (không đổi metadata quan sát)

## Exact Cleanup Plan (Step 3 — chưa duyệt)

**Chỉ** gỡ các path do Step 2 tạo:

1. Directory tree: `/Users/[redacted]/.cursor/skills/manage-project-skills`  
   (gồm `SKILL.md`, `references/`, `references/discovery-review.md`)
2. Fixture tree: `/private/tmp/pss-g05-alt3.lwsby3a2`  
   (gồm `project-a`, `project-b`, `logs`)

**Không** gỡ: `orca-computer-use`, bất kỳ skill/path nào khác dưới `~/.cursor` hoặc `~/.agents`.

Trước cleanup sẽ kiểm tra lại: `manage-project-skills` vẫn là directory (không symlink), checksum khớp bảng trên, `orca-computer-use` còn symlink.

## Stop

Dừng tại đây. **Chưa cleanup.** Chờ phê duyệt Step 3.

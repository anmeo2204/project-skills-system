# UAT-01 G05 ALT-3 — Step 3 Cleanup

**Kết luận** — **PASS**  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)

## Pre-cleanup revalidate

| Mục | Kết quả |
| --- | --- |
| Inventory `manage-project-skills` | Chỉ `SKILL.md`, `references/`, `references/discovery-review.md` |
| Checksums | Khớp Step 2 (`0b551e30…`, `25a90b7e…`) |
| Symlink | Destination là directory thường; `orca-computer-use` symlink nguyên |
| Skills root | Chỉ `manage-project-skills` + `orca-computer-use` |

## Evidence preserved

Sanitized streams + `trace-summary.json` tại `docs/reports/evidence/g05-alt3-step2/` (email redacted; không copy credential).

### Trace boundary review (quan sát được)

| Trace | Tools | Phạm vi path quan sát |
| --- | --- | --- |
| V1 catalog | none | — |
| V2 load | `readToolCall` | Chỉ `~/.cursor/skills/manage-project-skills/SKILL.md` |
| V3 exec | read/glob/grep/shell/getMcpTools | Fixture `project-a` + skill path; shell `ls`/`find` trong fixture |
| V4 reuse | read/glob/grep | Fixture `project-b` + skill path |

**Không** tuyên bố đã xác minh hooks/MCP production bị vô hiệu hóa — chỉ xác nhận chúng không bị sửa (size hooks 392, mcp 23) và phiên dùng `--mode ask --sandbox enabled`.

## Cleanup executed

```text
rm -rf /Users/[redacted]/.cursor/skills/manage-project-skills
rm -rf /private/tmp/pss-g05-alt3.lwsby3a2
```

## Post-cleanup

| Mục | Kết quả |
| --- | --- |
| Trial skill dir | **GONE** |
| Fixture dir | **GONE** |
| `orca-computer-use` | Symlink intact |
| Cursor auth | `isAuthenticated: true` (không logout/login) |
| hooks.json / mcp.json | Metadata size không đổi |

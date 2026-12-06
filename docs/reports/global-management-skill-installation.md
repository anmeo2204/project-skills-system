# Global Management Skill Installation Report

**Kết luận** — **GO** cho UAT-03 Skill Management sau khi Codex và Cursor đều **PASS** trên shared path.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Phê duyệt người dùng** — Shared Global Management Skill Approval trên PSS `8dd071b` và golang-core `938dcab`.  
**Đích đã cài** — `~/.agents/skills/manage-project-skills/`  
**Nguồn pin** — PSS `18aaeedccf886e58c6dc28aa4981629f75b7311b`  
**Giữ bản cài** — Có. Không cleanup vì đây là tài nguyên pilot thực tế.  
**Điểm dừng** — Trước UAT-03 Skill Management và UAT-04 Development Task.

Evidence: [`v1.0.2:docs/reports/evidence/global-mgmt-skill/`](https://github.com/anmeo2204/project-skills-system/tree/v1.0.2/docs/reports/evidence/global-mgmt-skill/) · Onboarding: [real-project-pilot-onboarding.md](real-project-pilot-onboarding.md)

## 1. Pilot evidence sync — golang-core

| Mục | Giá trị |
| --- | --- |
| Baseline trước onboarding | `05bbcc651f967cc71596286f2135124b7c920850` |
| Onboarding commit | `938dcab39f97b619083ce90e1e1cdabf38a6fd53` — *Add AGENTS.md with project working guidelines* |
| Remote `origin/master` / `HEAD` | Khớp `938dcab` |
| Working tree golang-core sau lượt này | Sạch; không commit/push golang-core |
| `AGENTS.md` SHA-256 | `022971ecc4b7250a83d62f1248d95ab72d00442afa48098a4c6a57ad87cc7cd6` (không đổi) |
| `.agents/rules/` và `.agents/knowledge/` | Tồn tại, rỗng (0 file), mode `0755`. Git không track thư mục rỗng; không thêm placeholder. Có thể tái tạo bằng `tools/workspace.py initialize`. |

## 2. Conflict check và provenance

Trước ghi, các đích sau **FREE**: `~/.agents/skills/manage-project-skills`, `~/.cursor/skills/manage-project-skills`, `~/.codex/skills/manage-project-skills`, `~/.cursor/skills-cursor/manage-project-skills`, `golang-core/.agents/skills/manage-project-skills`. Không có symlink gãy cùng tên. Quét frontmatter `name: manage-project-skills` dưới các root user-scope hiện có: không có hit ngoài nguồn PSS tác giả. Cha `~/.agents/skills` là directory writable mode `0755`.

Nguồn trích từ object Git đã pin:

| Tệp | Blob | SHA-256 |
| --- | --- | --- |
| `SKILL.md` | `b501fbe7053dd3a3a03b8e073f3164114ce417e8` | `0b551e30b4cb1f13d6b50746685a02cd07ebb2aebe27b680b68892067728eb93` |
| `references/discovery-review.md` | `191610d38b139dc949b022c943f5175fb7ece79b` | `25a90b7e641cd13df7752d4827c159df8522131e34e53101e4cb64631d55df46` |

Staging tại `<TMP_FIXTURE>` (ngoài discovery). Inventory staging chỉ hai file Markdown. Checksum staging khớp bảng trên. Rename cùng filesystem vào đích. Mode thư mục `0755`, file `0644`. Không overwrite tài nguyên hiện có. Không tạo bản sao tại `.cursor/skills`, `.codex/skills` hoặc project-scope. Không đổi provider config, credentials, Keychain hoặc Paseo.

## 3. Installation result

```text
<HOME>/.agents/skills/manage-project-skills/
<HOME>/.agents/skills/manage-project-skills/SKILL.md
<HOME>/.agents/skills/manage-project-skills/references/
<HOME>/.agents/skills/manage-project-skills/references/discovery-review.md
```

Checksum đích khớp nguồn pin sau cài và sau verification. Listing các skill khác dưới `~/.agents/skills` không đổi ngoài việc thêm đúng một thư mục mới. `~/.cursor/skills/orca-computer-use` symlink còn nguyên.

## 4. Codex / Cursor capability matrix

| Chiều | Codex CLI `0.173.0` | Cursor Agent `2026.12.02-8b70b6c` |
| --- | --- | --- |
| Binary đã xác minh | `<HOME>/.local/bin/codex` | `<HOME>/.local/share/cursor-agent/versions/2026.12.02-8b70b6c/cursor-agent` (không dùng alias PATH `cursor`/`agent`/`cursor-agent` → Grok) |
| Auth | `codex login status` = Logged in using ChatGPT (không đọc credential) | `cursor-agent status` = Logged in (không đọc credential) |
| User-scope discovery tại `~/.agents/skills` | **PASS** — `skills/list` scope `user` | **PASS** — native catalog, 0 tool call |
| Exact canonical path | **PASS** — `<HOME>/.agents/skills/manage-project-skills/SKILL.md` | **PASS** — cùng path |
| Skill selection | **PASS** — lượt inventory chọn skill user-scope | **PASS** — V2/V3/V4 chọn và đọc skill |
| `SKILL.md` loading | **PASS** — `cat` đúng canonical path | **PASS** — `readToolCall` đúng canonical path |
| Read-only inventory | **PASS** — fixture local skills = 0 | **PASS** — fixture local skills = 0 |
| Cross-project reuse | **PASS** — project-a và project-b cùng path user | **PASS** — V4 trên project-b |
| Không duplicate entry | **PASS** — đúng 1 mục `manage-project-skills` / CWD | **PASS** — đúng 1 dòng canonical trong catalog |
| Không đọc `discovery-review.md` khi chưa cần discovery | **PASS** — 0 lệnh đọc reference | **PASS** — 0 `readToolCall` tới reference |
| Provider-specific copy / symlink | Không tạo | Không tạo; shared path đủ |

Fixture run: `<TMP_FIXTURE>` với `project-a` và `project-b` (workspace initialized, không có `manage-project-skills` project-scope). Nested Cursor CLI không bị sandbox chặn trong lượt này.

## 5. Native discovery và loading evidence

| Ca | Agent | Evidence |
| --- | --- | --- |
| Catalog A/B | Codex | `v1.0.2:docs/reports/evidence/global-mgmt-skill/codex-catalog-summary.json`, `*-excerpt.json` |
| Inventory A | Codex | `v1.0.2:docs/reports/evidence/global-mgmt-skill/codex-v3-exec-a.jsonl` |
| Reuse B | Codex | `v1.0.2:docs/reports/evidence/global-mgmt-skill/codex-v4-reuse-b.jsonl` |
| Catalog A | Cursor | `v1.0.2:docs/reports/evidence/global-mgmt-skill/cursor-v1-catalog-a.stream.jsonl` — marker `USER_SCOPE_MANAGE_PROJECT_SKILLS`, `tool_calls=0` |
| Load A | Cursor | `v1.0.2:docs/reports/evidence/global-mgmt-skill/cursor-v2-load-a.stream.jsonl` — chỉ đọc canonical `SKILL.md` |
| Inventory A | Cursor | `v1.0.2:docs/reports/evidence/global-mgmt-skill/cursor-v3-exec-a.stream.jsonl` |
| Reuse B | Cursor | `v1.0.2:docs/reports/evidence/global-mgmt-skill/cursor-v4-reuse-b.stream.jsonl` |
| Trace summary | Cursor | `v1.0.2:docs/reports/evidence/global-mgmt-skill/cursor-trace-summary.json` |

## 6. Preservation verification

| Kiểm tra | Kết quả |
| --- | --- |
| Checksum hai file đích | Khớp pin sau verification |
| Không có bản `~/.cursor/skills/manage-project-skills` | Absent |
| Không có bản `~/.codex/skills/manage-project-skills` | Absent |
| Không có bản project-scope trên golang-core hoặc fixture | Absent |
| `orca-computer-use` symlink | Còn `../../.agents/skills/orca-computer-use` |
| golang-core HEAD / working tree | `938dcab` / sạch |
| Provider config / Keychain / Paseo | Không đụng |

Chi tiết: `v1.0.2:docs/reports/evidence/global-mgmt-skill/preservation.json`.

## 7. Rollback plan (chỉ khi cần — chưa thực hiện)

1. Xác minh đích vẫn là directory copy (không symlink) và checksum vẫn khớp bảng pin.  
2. Gỡ đúng cây `<HOME>/.agents/skills/manage-project-skills/` gồm hai file và thư mục `references/` do lượt cài tạo.  
3. Không đụng skill khác dưới `~/.agents/skills` hoặc `orca-computer-use`.  
4. Chạy lại `skills/list` / native catalog để xác nhận entry biến mất.  
5. Dừng nếu phát hiện local edit mới của người dùng trên hai file.

## 8. Acceptance và quyết định UAT-03

| Tiêu chí | Kết quả |
| --- | --- |
| Workspace Onboarding | PASS (đã chấp nhận) |
| Shared Global Installation | PASS |
| Codex shared-path runtime | PASS |
| Cursor shared-path runtime | PASS |
| Giữ bản cài thành công | Có |
| UAT-03 / UAT-04 trong lượt này | Không mở |

**GO** — đủ điều kiện để người dùng duyệt mở UAT-03 Skill Management trên Real Project Pilot. Không tự mở UAT-03/UAT-04 trong lượt này.

Cập nhật sau extended verification: Kiro và Antigravity native shared-path cũng **PASS**; Paseo còn PARTIAL. Xem [Extended Verification](global-management-skill-extended-verification.md) và quyết định **CONDITIONAL GO**.

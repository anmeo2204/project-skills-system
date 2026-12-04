# Kiro Runtime Discovery Investigation — CLI native vs Paseo ACP

**Kết luận** — **CONDITIONAL GO** cho canonical shared skills tại `~/.agents` trên Kiro CLI native. **NO-GO** nếu tuyên bố Paseo Kiro đã ngang Discovery với native trên path `.agents`.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Phạm vi** — Read-only. Không tạo symlink/copy/adapter; không sửa golang-core, AGENTS.md, Global Skills, provider config hay credentials.  
**Điểm dừng** — Trước khi triển khai giải pháp; chờ người dùng review.

## Nguồn đối chiếu

| Nguồn | Vai trò |
| --- | --- |
| golang-core `b173526` · `docs/project-skills-diagnostic-2026-12-04.md` (ngoài repo PSS) | UAT thực tế: catalog chỉ `~/.kiro/skills` |
| [Extended Global Management Skill Verification](global-management-skill-extended-verification.md) | Native `kiro-cli chat` PASS trên `~/.agents/skills` |
| [M4 Functional Verification](M4-functional-verification.md) · [M4 Closure](M4-closure.md) | Fixture Paseo qua `.kiro/skills` symlink; global M4 đặt dưới `$KIRO_HOME/skills` |
| [Kiro Skills docs](https://kiro.dev/docs/skills/) · CLI ≥3.7.1 | Official: load thêm `.agents/skills` và `~/.agents/skills`; custom agent cần `skill://` |
| [Kiro ACP docs](https://kiro.dev/docs/cli/acp/) | `acp.agentEngine` tách khỏi `chat.agentEngine`; `--agent` chỉ V2 |
| Paseo `~/.paseo/config.json` (đọc) · `daemon.log` | Launch args + `_kiro.dev/commands/available` |

## 1. Root cause

Khác biệt không phải “PSS sai path”, mà **hai bề mặt runtime**:

1. **`kiro-cli chat` (engine v3)** — native catalog gồm `~/.kiro/skills` **và** `~/.agents/skills` (evidence extended: ~30 skill user-scope, gồm `manage-project-skills`).
2. **Paseo → `kiro-cli acp`** (production) — advertise skill qua `_kiro.dev/commands/available` với **`prompts: [2]`**, khớp đúng nội dung `~/.kiro/skills` (`graphify`, `orca-computer-use`). Không có `manage-project-skills` hay `golang-security`.
3. **M4 Paseo PASS** dựa fixture **`.kiro/skills → ../.agents/skills`** và/hoặc cài global vào **`$KIRO_HOME/skills`**, không chứng minh ACP native discovery trên shared `~/.agents/skills`.
4. **`AGENTS.md` manual discovery** bị bỏ qua — lớp hành vi model, không phải file không đọc được (accessibility path tường minh vẫn VERIFIED).

Topology đĩa tại thời điểm điều tra:

| Path | Trạng thái |
| --- | --- |
| `~/.agents/skills/manage-project-skills/` | Có (shared install) |
| `~/.kiro/skills/manage-project-skills` | **Absent** |
| `~/.kiro/skills/` | Chỉ `graphify` + symlink `orca-computer-use` |
| golang-core `.agents/skills/golang-security/` | Có |
| golang-core `.kiro/` | **Absent** |

## 2. CLI vs Paseo capability matrix

| Chiều | Kiro CLI native (`chat`, engine v3) | Paseo → `kiro-cli acp` (production) |
| --- | --- | --- |
| Binary | `/Users/anmeo2204/.local/bin/kiro-cli` **3.8.2** | Cùng binary **3.8.2** |
| Launch | `kiro-cli chat --agent-engine v3 …` (extended) | `kiro-cli acp --trust-tools @flowly/…` — **không** `--agent-engine` |
| `chat.agentEngine` | `v3` (global) | n/a cho ACP |
| `acp.agentEngine` | — | **unset** |
| Session UAT | Fixture extended | Paseo agent `ec0bbfea-834f-4065-8504-0c7ceb4bd3f2`, mode `kiro_default`, CWD Git root golang-core |
| Discover `~/.kiro/skills` | Có | Có (2 prompts) |
| Discover `~/.agents/skills` | **PASS** | **FAIL** quan sát được (0 Global Management Skill) |
| Discover project `.agents/skills` | Docs ≥3.7.1 có; **chưa đo** trên golang-core native trong lượt này | **FAIL** (`golang-security` vắng catalog) |
| Đọc canonical khi chỉ định path | Có | Có |
| Composer / vendor notify | n/a | **Gãy**: `_kiro.dev/commands/available` → `Method not found` trên daemon 0.18.1 |
| Custom agent `resources` | Default auto-load; custom cần `skill://` (docs ví dụ chỉ `.kiro`) | Mode bundled `kiro_default` |

## 3. Verified evidence và NOT VERIFIED

### VERIFIED

- Shared Management Skill chỉ cài tại `~/.agents/skills/manage-project-skills/` (không bản `.kiro`).
- Native chat discovers shared `.agents` path ([extended verification](global-management-skill-extended-verification.md)).
- Paseo Kiro UAT catalog ≡ `~/.kiro/skills` (diagnostic + daemon `prompts: [2]`).
- M4 Paseo dựa symlink / `$KIRO_HOME/skills`, không chứng minh ACP native `.agents`.
- Accessibility: đọc `SKILL.md` canonical khi chỉ path vẫn được.
- Paseo 0.18.1 drop notification `_kiro.dev/commands/available` (và một số vendor notify khác).

### NOT VERIFIED

- Default harness của `kiro-cli acp` khi `acp.agentEngine` unset (V2 vs V3).
- `kiro-cli acp --agent-engine v3` trên cùng CWD golang-core có khôi phục catalog `.agents` hay không.
- Project `.agents/skills` trên native `chat` tại golang-core (chỉ xác minh docs + failure trên Paseo).
- IDE Kiro vs CLI (ngoài phiên Paseo này).

## 4. Recommended minimal solution (chưa triển khai)

1. **Giữ canonical** tại `~/.agents/skills` (user) và `.agents/skills` (project). Không symlink/copy/adapter provider-specific.
2. **Phép đo follow-up (cần duyệt):** cùng CWD golang-core, so catalog `kiro-cli chat` vs `kiro-cli acp` ± `--agent-engine v3`. Nếu V3 ACP PASS → chỉnh Paseo provider command thêm `--agent-engine v3` (đổi config provider — cần phê duyệt riêng).
3. **Tạm thời cho pilot:** skill-critical work dùng **Kiro CLI native**; Paseo Kiro giữ **PARTIAL** cho Discovery `.agents`.
4. **Mitigation mềm:** task/prompt chỉ rõ path `SKILL.md` khi catalog thiếu — không thay native discovery; đã thấy model bỏ qua chỉ dẫn `AGENTS.md` một lần.

## 5. Ảnh hưởng

| Trục | Ảnh hưởng thực tế |
| --- | --- |
| Portability | Canonical `.agents` vẫn đúng cho Codex/Cursor/Antigravity + Kiro **chat**. Paseo Kiro chưa portable theo cùng path. |
| Maintainability | Copy/symlink sang `.kiro` phá single-source — **không khuyến nghị**. |
| Token | Catalog hẹp trên Paseo = ít metadata skill; thiếu skill → dễ đọc source rộng hơn, tốn token và bỏ quy trình chuyên biệt (`golang-security`). |

## 6. Quyết định

| Câu hỏi | Kết luận |
| --- | --- |
| Giữ kiến trúc PSS shared `.agents`? | **CONDITIONAL GO** — native Kiro đủ evidence |
| Tuyên bố Paseo Kiro Discovery parity trên `.agents`? | **NO-GO** cho đến khi ACP catalog được xác minh/sửa |
| Mở UAT phụ thuộc native catalog Kiro-on-Paseo? | **NO-GO** / giữ PARTIAL |
| Triển khai giải pháp trong lượt này? | **Không** — dừng chờ review |

## 7. Next action đề xuất cho người dùng

1. Review báo cáo này.  
2. Duyệt phép đo ACP `± --agent-engine v3` (read-only catalog) **hoặc** chấp nhận limitation Paseo Kiro và tiếp UAT-03 chỉ trên CLI native.  
3. Không tự sửa provider config / không phát hành v1.0.0 trong bước điều tra.

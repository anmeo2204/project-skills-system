# Compatibility Backlog

Cập nhật sau UAT-01 Closure, R2.3 / `v1.0.1`, và chẩn đoán Cursor `paths` 2026-12-07 · [UAT-01 Closure](UAT-01-closure.md) · [R2.3](R2.3-paseo-native-runtime-acceptance.md) · [paths discovery](cursor-project-skills-paths-discovery.md)

## Required Verification Before Release

| Mục | Trạng thái | Ghi chú |
| --- | --- | --- |
| Cursor Global Management Skill (G05) | **PASS / RESOLVED** | ALT-3 controlled `~/.cursor/skills` + cleanup |
| Cursor Native Skill Discovery (G06) | **PASS / RESOLVED** | Catalog session cho skill **unscoped**; tách G10 |
| Cursor Loading qua ACP | PASS | M6 |
| Codex / Cursor Management Skill runtime (R2.2) | **PASS** | Ứng viên `7363e23` |
| Kiro / Antigravity qua Paseo 0.18.1 (R2.3) | **PASS chức năng** | Path/tool loading; không full native catalog qua Paseo |

## Deferred Compatibility Improvements

| Mục | Trạng thái | Workaround |
| --- | --- | --- |
| Cursor Desktop / interactive Picker (G10) | Deferred | CLI/ACP |
| Cursor path-scoped Project Skills trong `<agent_skills>` (CLI/ACP `2026.12.02-8b70b6c`) | **Documented limitation** | Skill có `paths:` ABSENT khỏi native catalog; unscoped vẫn PRESENT. Không mapping `.cursor/skills` chỉ để chữa triệu chứng. Project cần auto-catalog/selection: bỏ hoặc nới `paths`, hoặc chấp nhận chỉ định/slash/path load. [Report](cursor-project-skills-paths-discovery.md) |
| Grok Build CLI `2.0.21 [unified]`, Project Skills có `paths:` | **inspect có, Ask một lần không thấy** | macOS 27.2.1 arm64. Fixture đã trusted: `grok inspect` ở root và `sub/` liệt kê skill không `paths` và skill `paths: ["**/*.go"]`, nguồn `project`. Probe Ask `grok/grok-4.7` qua Paseo `0.21.3` tại root báo token chỉ dẫn PRESENT, skill không `paths` AVAILABLE, skill có `paths` MISSING. Mỗi ca một lần. Chưa thu catalog ACP thô. [Kết quả đo](../provider-setup.md#grok-build-cli) |
| Antigravity interactive Picker | Deferred | Slash/catalog |
| Kiro nested CWD | Deferred | Git root + AGENTS service |
| Kiro `.agents` native catalog qua Paseo production (L1) | Accepted limitation | Explicit path/tool load; native CLI/ACP V3 ngoài Paseo |
| Antigravity independent catalog protocol capture | Qualified / limited | Functional load evidence; permit + cleanup brain khi thử qua Paseo |

## Nguyên tắc

1. Required G05/G06 đã RESOLVED tại UAT-01.  
2. Deferred items không tự miễn nếu Final Acceptance yêu cầu chúng.  
3. Ghi agent, phiên bản, môi trường và cách kiểm tra.
4. `v1.0.1` **không** tuyên bố full native discovery trên mọi provider.

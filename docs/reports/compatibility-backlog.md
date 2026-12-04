# Compatibility Backlog

Cập nhật sau UAT-01 Closure · [UAT-01 Closure](UAT-01-closure.md)

## Required Verification Before Release

| Mục | Trạng thái | Ghi chú |
| --- | --- | --- |
| Cursor Global Management Skill (G05) | **PASS / RESOLVED** | ALT-3 controlled `~/.cursor/skills` + cleanup |
| Cursor Native Skill Discovery (G06) | **PASS / RESOLVED** | Catalog session; tách G10 |
| Cursor Loading qua ACP | PASS | M6 |

## Deferred Compatibility Improvements

| Mục | Trạng thái | Workaround |
| --- | --- | --- |
| Cursor Desktop / interactive Picker (G10) | Deferred | CLI/ACP |
| Antigravity interactive Picker | Deferred | Slash/catalog |
| Kiro nested CWD | Deferred | Git root + AGENTS service |

## Nguyên tắc

1. Required G05/G06 đã RESOLVED tại UAT-01.  
2. Deferred items không tự miễn nếu Final Acceptance yêu cầu chúng.  
3. Ghi agent, phiên bản, môi trường và cách kiểm tra.

# Compatibility Backlog

Cập nhật sau UAT-01 · [PSS-15](../decisions.md#pss-15--chấp-nhận-uat-00-và-ủy-quyền-uat-01) · [UAT-01 Readiness](UAT-01-readiness.md)

Không đánh `PASS` khi thiếu evidence. Không Adapter/Wrapper/nhân bản Skill chỉ để đạt PASS. Không hạ Security Policy.

## Required Verification Before Release

| Mục | Trạng thái | Ảnh hưởng thực tế | Ghi chú |
| --- | --- | --- | --- |
| Cursor Global Management Skill Distribution (G05) | NOT VERIFIED | Không chứng minh user-global an toàn: isolated HOME vẫn dùng Login Keychain chung; login fail exit 154 | Official paths giữ nguyên. Không xóa Keychain. Phương án ALT-1/2/3: [auth analysis](UAT-01-g05-auth-analysis.md) |
| Cursor Native Skill Discovery (G06) | **PASS** | Project skills trong `.agents/skills/` xuất hiện ở catalog session không qua glob | Desktop/Picker **không** thuộc tiêu chí này (G10) |
| Cursor Loading qua ACP | PASS | Giữ evidence M6 | — |

## Deferred Compatibility Improvements

| Mục | Trạng thái | Workaround |
| --- | --- | --- |
| Cursor Desktop / interactive Picker (G10) | Deferred | CLI/ACP |
| Antigravity interactive Picker | Deferred | Slash/catalog |
| Kiro nested CWD | Deferred | Git root + AGENTS service |

## Nguyên tắc

1. Required items chưa PASS phải hiện diện tại Release Gate.
2. G06 PASS không suy ra G05 hoặc G10 PASS.
3. Ghi agent, phiên bản, môi trường và cách kiểm tra.

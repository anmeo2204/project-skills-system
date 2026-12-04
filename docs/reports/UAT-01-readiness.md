# UAT-01 — Release Readiness

**Baseline implementation** — `898dcde` (+ commit UAT-01 này) · 2026-12-04 (Asia/Ho_Chi_Minh)  
**Ủy quyền** — [PSS-15](../decisions.md#pss-15--chấp-nhận-uat-00-và-ủy-quyền-uat-01)  
**Cổng** — UAT Entry Gate: **READY** (đã mở). v1.0.0 Release Gate: **NOT READY**.

Giữ nguyên kết luận [UAT-00](UAT-00-cross-milestone-audit.md). Không tự miễn G05/G06. Không phát hành v1.0.0.

## Priority 1 — Cursor Compatibility

| ID | Kết quả UAT-01 | Evidence |
| --- | --- | --- |
| G06 Native Skill Discovery | **PASS** (bắt buộc; tách khỏi G10) | [UAT-01 Cursor G05/G06](UAT-01-cursor-g05-g06.md) — catalog session liệt kê `pss-native-probe` với 0 filesystem tool |
| G05 Global Management Skill | **NOT VERIFIED** | Isolated HOME không tách macOS Keychain; login fail exit 154. [Auth analysis](UAT-01-g05-auth-analysis.md) — chờ ALT-1/2/3 |
| G10 Desktop/Picker | DEFERRED | Không đổi |

## Priority 2 — Distribution & User Experience

Trên fixture `/private/tmp/pss-uat01.*/fresh-install`:

1. `workspace.py initialize` → cấu trúc PSS
2. `rules_knowledge` init rule/knowledge
3. `npx skills@1.10.0 add` Management Skill → `.agents/skills/manage-project-skills`
4. `skills list` / inventory / agents-check OK
5. `skills remove` → thư mục gỡ sạch (`UNINSTALL_OK`)
6. Copy sang path portable-B → `inspect` khớp

Hướng dẫn theo Provider: [provider-setup.md](../provider-setup.md).

Management Skill Distribution theo Provider: Codex/Kiro/Antigravity giữ evidence M4; Cursor project-scope OK; Cursor user-global = G05 còn mở.

## Priority 3 — Quality & Documentation

| Mục | Kết quả |
| --- | --- |
| G15 Lifecycle smoke | Đã thêm `tests/test_skill_lifecycle_smoke.py` (npx skills 1.10.0 add/remove, fixture cô lập) |
| G16 architecture.md | Đồng bộ mục quyết định PSS-07; giữ khối lịch sử M0 |
| Compatibility Backlog / Gap Register / Final Acceptance | Cập nhật theo UAT-01 |
| README / User Guide | Liên kết provider-setup và trạng thái G05/G06 |
| Regression | Xem bên dưới |

## Regression tests

```text
python3 -B -m unittest discover -s tests -v
```

Kỳ vọng: Workspace + RulesKnowledge + SkillLifecycleSmoke đều OK (smoke cần `npx`).

## Đề xuất UAT-02 trên project thật

1. Người dùng hoàn tất runbook G05 (login HOME cô lập) hoặc chấp nhận limitation tường minh cho user-global Cursor.
2. Chọn **một** project thật ngoài production critical (hoặc bản sao được phép).
3. Chạy initialize → optional Management Skill → một task workflow đại diện trên ≥2 Provider.
4. Xác nhận không ghi ngoài project; gỡ skill thử nếu đã cài.
5. Ghi evidence và quyết định Release Gate.

## Kết luận UAT-01 → UAT-02

**NOT READY cho UAT-02** với tư cách sẵn sàng đóng Release Gate.

Lý do: **G05 vẫn NOT VERIFIED** (provider auth/keychain isolation limitation trên macOS). G06 đã PASS.

Sau khi người dùng duyệt **ALT-1** (limitation), **ALT-2** (file-store login tự thử), hoặc **ALT-3** (probe tạm trên `~/.cursor/skills`) theo [auth analysis](UAT-01-g05-auth-analysis.md), cập nhật G05 rồi mở UAT-02.

Dừng tại đây để người dùng review. Không phát hành v1.0.0.

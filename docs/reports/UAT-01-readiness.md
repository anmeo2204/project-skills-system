# UAT-01 — Release Readiness

**Baseline implementation** — `898dcde` (+ commit UAT-01 này) · 2026-12-04 (Asia/Ho_Chi_Minh)  
**Ủy quyền** — [PSS-15](../decisions.md#pss-15--chấp-nhận-uat-00-và-ủy-quyền-uat-01)  
**Cổng** — UAT-01 **GO** · UAT-02 Entry **READY** · v1.0.0 **AWAITING FINAL ACCEPTANCE**.  
**Closure** — [UAT-01 Closure](UAT-01-closure.md)

Giữ nguyên kết luận [UAT-00](UAT-00-cross-milestone-audit.md). Không tự miễn tiêu chí. Không phát hành v1.0.0.

## Priority 1 — Cursor Compatibility

| ID | Kết quả UAT-01 | Evidence |
| --- | --- | --- |
| G06 Native Skill Discovery | **PASS / RESOLVED** | [UAT-01 Cursor G05/G06](UAT-01-cursor-g05-g06.md) |
| G05 Global Management Skill | **PASS / RESOLVED** | ALT-3 [Step 2](UAT-01-g05-alt3-step2.md) + [Cleanup](UAT-01-g05-alt3-step3-cleanup.md) |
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

Management Skill Distribution: Codex/Kiro/Antigravity (M4); Cursor project-scope + user-global ALT-3 (UAT-01) **PASS**.

## Priority 3 — Quality & Documentation

| Mục | Kết quả |
| --- | --- |
| G15 Lifecycle smoke | PASS — isolated HOME / npm cache / XDG |
| G16 architecture.md | PASS |
| Compatibility Backlog / Gap Register / Final Acceptance | Đồng bộ G05/G06 RESOLVED |
| README / User Guide / Provider Setup | Đồng bộ |
| Regression | **8/8 PASS** (thực tế) |

## Regression tests

```text
python3 -B -m unittest discover -s tests -v
# Ran 8 tests · OK · 0 FAIL · 0 SKIP
```

## Đề xuất UAT-02 trên project thật

Xem [UAT-01 Closure](UAT-01-closure.md#đề-xuất-uat-02-trên-project-thật). Chờ người dùng chọn project và phê duyệt.

## Kết luận UAT-01 → UAT-02

G05/G06 **RESOLVED**. Cleanup + Step 4 hoàn tất. Xem [UAT-01 Closure — GO](UAT-01-closure.md): **UAT-02 Entry READY**; Release Gate AWAITING FINAL ACCEPTANCE.

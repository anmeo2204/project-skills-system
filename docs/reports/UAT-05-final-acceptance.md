# UAT-05 Final Acceptance Report

**Khuyến nghị Technical Acceptance** — **CONDITIONAL GO** cho PSS v1.0.0. L1–L9 đã được chấp nhận.

**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `2daccde0fbe76d456fc4bbf440989dd3c25eff98`  
**Pilot** — `golang-core` `master` @ `e98c9b7ac1f33b64f1c8e471a6746742443c443e` (đọc chỉ đọc)  
**Release candidate tại UAT-05** — commit báo cáo gốc `1fdc274`.

## 1. Kết quả xác minh

| Phase | Kết quả | Bằng chứng |
| --- | --- | --- |
| 1. License & Portability | **PASS** — G21-LIC RESOLVED | Mục 2 |
| 2. License Management Convention | **DONE** | `.agents/skills/manage-project-skills/` (SKILL.md, references/discovery-review.md), `docs/skill-lifecycle.md`, `docs/workspace.md`, `docs/user-guide.md` |
| 4. Reconciliation + regression | **PASS** | `python3 -m unittest discover -s tests -v` → 8/8 OK; 107 tệp JSON/JSONL tracked đều parse được |

## 2. Phase 1 — golang-core (kiểm tra độc lập, chỉ đọc)

| Tiêu chí | Kết quả | Cách kiểm tra |
| --- | --- | --- |
| Lockfile portable, nguồn GitHub | PASS | `skills-lock.json` v2: `sourceType: github`, `source: samber/cc-skills-golang`, không còn đường dẫn `/tmp` |
| Revision upstream bất biến | PASS | `commit: 545e9d9aaf00df6a5ac8ff6c7bb3f977a6621bbf` |
| Nội dung skill giữ nguyên | PASS | Tính lại SHA-256 14/14 tệp trong `.agents/skills/golang-security/`, khớp bảng trong báo cáo remediation; `computedHash` 050d0407… |
| MIT license giữ nguyên | PASS | `.agents/licenses/golang-security.LICENSE`, 1070 byte, SHA-256 `a6735e38…ead58`, trùng byte với `LICENSE` ở commit `e98c9b7^` |
| CLI tracking sạch | Theo báo cáo remediation: `skills@1.10.1 list --json` → `tracked` | **Không chạy lại** trong lượt này để tránh ghi vào golang-core |
| Frozen-lockfile restoration | Theo báo cáo remediation: PASS trong checkout cô lập | **Không chạy lại**, cùng lý do |
| Không có bản sao/symlink theo provider | PASS | `HEAD == e98c9b7`, 0 symlink trong `.agents/`; `.claude/skills/` rỗng, có từ trước và không do remediation tạo |

## 3. Phase 2 — Quy ước license ngoài

`.agents/licenses/<skill-name>.LICENSE` dùng khi license upstream nằm ngoài thư mục skill và Skills CLI chính thức không sao chép. Thư mục là tùy chọn, tạo khi cần. Không thêm installer, script, adapter hay schema lockfile. Hướng dẫn cài đặt, cập nhật, khôi phục, gỡ bỏ và phân phối độc lập nằm trong `references/discovery-review.md` và `docs/skill-lifecycle.md`. Bản skill global đã cài không bị sửa.

## 4. Capability matrix cuối

| Năng lực / Provider | Kết quả | Ghi chú |
| --- | --- | --- |
| Workspace onboarding | PASS | Pilot onboarding PASS; `tools/workspace.py` có test |
| Lifecycle (add/update/restore/remove) | PASS | Smoke test + pilot restore |
| License/provenance | PASS | Mục 2, 3 |
| Lockfile portability | PASS | Mục 2 |
| Codex (native/Paseo) | PASS | Phạm vi đã đo |
| Cursor (native/Paseo) | PASS | G05/G06 RESOLVED; Desktop/Picker deferred (G10) |
| Antigravity (Paseo) | QUALIFIED PASS | Runtime load PASS; catalog protocol chưa được capture độc lập |
| Kiro CLI native V3 / ACP V3 trực tiếp | PASS | `.agents` discovery/load |
| Kiro qua Paseo production | LIMITATION | Production là ACP V2 + `--trust-tools` sau rollback G21.2; autonomous real-task **NOT VERIFIED** |
| Flowly trên Kiro ACP V3 | DEFERRED | Nguyên nhân chưa xác minh |
| Negative skill selection | PASS | Codex/Cursor/Antigravity |
| Regression | PASS | 8/8 |

## 6. Limitation đã được user chấp nhận (L1–L9)

Ngày 2026-12-04, người dùng **ACCEPTED** tường minh L1–L9. Mô tả kỹ thuật gốc giữ nguyên.

| ID | Limitation | Trạng thái |
| --- | --- | --- |
| L1 | Kiro qua Paseo production dùng V2 + `--trust-tools`, `.agents` discovery hạn chế (G21 CLOSED) | **ACCEPTED** (kèm ghi chú) |
| L2 | Kiro autonomous real-task qua Paseo NOT VERIFIED | **ACCEPTED** |
| L3 | Antigravity catalog protocol chưa capture độc lập (Qualified PASS) | **ACCEPTED** |
| L4 | Flowly@Kiro ACP V3 chưa rõ nguyên nhân (task Paseo Ecosystem) | **ACCEPTED**; vẫn deferred cho Paseo Ecosystem |
| L5 | G08 Kiro nested CWD (dùng Git root) | **ACCEPTED** |
| L6 | G09/G10 Antigravity/Cursor Desktop Picker | **ACCEPTED** (deferred) |
| L7 | G11 chỉ đo portability path-B cùng host | **ACCEPTED** |
| L8 | G12–G14 catalog biến động, conflict ngữ nghĩa, ước lượng token | **ACCEPTED** |
| L9 | G17–G18 matrix lịch sử, stack markers | **ACCEPTED** |

Đã bỏ khỏi danh sách: "skills CLI không sao chép LICENSE gốc". Quy ước `.agents/licenses/` đã xử lý và có xác minh pilot.

## 8. Checklist release

- [x] Regression 8/8 PASS
- [x] Working tree sanitized, quét hai lần
- [x] Gap register, STATE, README, FINAL-acceptance đồng bộ
- [x] Pilot license + portability PASS
- [x] User chấp nhận L1–L9
- [ ] User chấp nhận Final Acceptance
- [ ] Quyền riêng để tạo tag/publish `v1.0.0`

## 9. Khuyến nghị gốc

**CONDITIONAL GO.** Không còn blocker kỹ thuật. Release cần các mục chưa tick ở mục 8.

## 10. Không thực hiện trong lượt UAT-05 gốc

Không tag/publish, không đổi Paseo config, không restart daemon, không sửa Flowly hay golang-core, không thêm installer/adapter/symlink, không sửa skill global.

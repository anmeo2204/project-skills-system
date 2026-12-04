# UAT-05 Final Acceptance Report

> Cập nhật PSS-19: mục G23-CRED và G23-GHCACHE trong checklist là OPEN / DEFERRED SECURITY RISKS, không còn chặn phát hành. Chưa khắc phục. [PSS-19](../decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred)

> Trạng thái sau UAT-05C — Option B đã hoàn tất trên production, G23-HIST **RESOLVED** trong lịch sử Git reachable. G23-CRED và G23-GHCACHE **OPEN**. Final Acceptance và Release Authorization riêng đều chờ duyệt. `v1.0.0` chưa phát hành. [Ánh xạ commit trước rewrite](UAT-05C-production-history-remediation.md#5-ánh-xạ-commit) · [Release gates](FINAL-acceptance.md#release-gates)

**Khuyến nghị Technical Acceptance** — **CONDITIONAL GO** cho PSS v1.0.0. L1–L9 đã được chấp nhận.

**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `2daccde0fbe76d456fc4bbf440989dd3c25eff98`  
**Pilot** — `golang-core` `master` @ `e98c9b7ac1f33b64f1c8e471a6746742443c443e` (đọc chỉ đọc)  
**Release candidate tại UAT-05** — commit báo cáo gốc `1fdc274`, được ánh xạ sang `f427cc6` sau rewrite. [Ánh xạ UAT-05C](UAT-05C-production-history-remediation.md#5-ánh-xạ-commit)

## 1. Kết quả xác minh

| Phase | Kết quả | Bằng chứng |
| --- | --- | --- |
| 1. License & Portability | **PASS** — G21-LIC RESOLVED | Mục 2 |
| 2. License Management Convention | **DONE** | `.agents/skills/manage-project-skills/` (SKILL.md, references/discovery-review.md), `docs/skill-lifecycle.md`, `docs/workspace.md`, `docs/user-guide.md` |
| 3. G23 Evidence Review | **PASS** working tree; historical exposure **CONFIRMED** | Mục 5 |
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

## 5. Phase 3 — G23

**Working tree:** quét lần 1 (`git grep`) và lần 2 (Python regex độc lập) không còn path tuyệt đối thuộc home/volume, file URI, UUID, email, hostname. Còn lại chỉ là placeholder (`<HOME>`, `<PILOT_REPO>`, `<REDACTED_*>`), `/tmp/...` minh họa, ID finding `F-01..F-06` không kèm chi tiết, và slug GitHub công khai `anmeo2204/project-skills-system` dùng cho quyền Git. Không tìm thấy token theo mẫu (API key, GitHub token, AWS key, private key, bearer). UAT-05B bổ sung quét theo ngữ cảnh và tìm thấy một giá trị dạng mật khẩu seed dev của pilot trong lịch sử; tree hiện tại sạch. Tree hiện tại không chứa giá trị này.

**Lịch sử Git tại thời điểm UAT-05, trước UAT-05C (repo PUBLIC, `origin/main` = `2daccde`, 32 commit):** exposure đã xác nhận.

| Loại | Số tệp khớp | Mức độ |
| --- | --- | --- |
| Path home / volume | 48 / 51 | Thấp đến trung bình |
| File URI | 20 | Thấp |
| UUID (session/workspace) | 29 | Thấp |
| Username máy trong path | 57 | Thấp (trùng owner GitHub công khai) |
| Tên repo pilot | 63 | Thấp, vẫn có trong tài liệu hiện hành |
| **Chi tiết finding bảo mật pilot** | **2 tệp** có chi tiết (thêm 2 tệp chỉ ghi khoảng ID F-01..F-06) | **Cao nếu pilot chưa khắc phục** |
| Giá trị dạng mật khẩu seed dev của pilot | 2 tệp (cùng 2 tệp chi tiết) | Phát hiện ở UAT-05B bằng quét ngữ cảnh; phép quét mẫu token ban đầu không bắt được |
| Token / API key / email | 0 | Không phát hiện |

UAT-05 chỉ đánh giá exposure. UAT-05C sau đó thực thi rewrite và xác minh kết quả. [Historical exposure assessment](evidence/g23-sanitization/historical-exposure-assessment.json) · [UAT-05C](UAT-05C-production-history-remediation.md#3-ma-trận-xác-minh)

## 6. Limitation đã được user chấp nhận (L1–L9)

Cập nhật UAT-05B (2026-12-04): người dùng **ACCEPTED** tường minh L1–L9. Mô tả kỹ thuật gốc giữ nguyên. L10 không thuộc nhóm này.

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
| L10 | Exposure lịch sử G23-HIST | **Option B đã thực thi**: lịch sử reachable REMEDIATED; cache GitHub và credential pilot OPEN ([UAT-05C](UAT-05C-production-history-remediation.md)) |

Đã bỏ khỏi danh sách: "skills CLI không sao chép LICENSE gốc". Quy ước `.agents/licenses/` đã xử lý và có xác minh pilot.

## 7. Quyết định exposure lịch sử

**Đã chọn: Option B.** Preflight và dry run: [UAT-05B](UAT-05B-history-remediation-preflight.md). Danh sách lựa chọn gốc:

- **A. Chấp nhận.** Không thay đổi.
- **B. Scrub có chọn lọc** 4 tệp chứa chi tiết finding bằng `git filter-repo`, rồi force-push. Cần quyền riêng. Mọi clone, fork và cache GitHub cũ vẫn có thể còn dữ liệu.
- **C. Scrub mọi loại** ở mục 5.

Khuyến nghị gốc: B nếu finding của pilot chưa khắc phục, ngược lại A. Chủ pilot nên đổi hoặc vô hiệu giá trị mật khẩu seed dev nếu từng dùng ngoài máy phát triển.

## 8. Checklist release

- [x] Regression 8/8 PASS
- [x] Working tree sanitized, quét hai lần
- [x] Gap register, STATE, README, FINAL-acceptance đồng bộ
- [x] Pilot license + portability PASS
- [x] User chấp nhận L1–L9
- [x] User chọn Option B cho exposure lịch sử
- [x] Rewrite/force-push production đã thực thi (UAT-05C)
- [ ] G23-GHCACHE: yêu cầu Support đã soạn và chưa gửi. Xác minh purge hoặc ghi nhận chấp nhận tường minh rủi ro tồn dư trước phát hành.
- [ ] G23-CRED: xác nhận độc lập credential đã lộ không còn hợp lệ trong phiên bảo mật riêng (cổng phát hành bắt buộc được đề xuất).
- [ ] User chấp nhận Final Acceptance
- [ ] Quyền riêng để tạo tag/publish `v1.0.0`

## 9. Khuyến nghị gốc trước UAT-05C

**CONDITIONAL GO.** Không còn blocker kỹ thuật. Release cần các mục chưa tick ở mục 8. Nếu chi tiết finding bảo mật pilot không được phép công khai, user nên chọn B hoặc C ở mục 7.

Option B sau đó được duyệt và thực thi. [UAT-05C](UAT-05C-production-history-remediation.md) · [Release gates hiện hành](FINAL-acceptance.md#release-gates)

## 10. Không thực hiện trong lượt UAT-05 gốc

Không tag/publish, không đổi Paseo config, không restart daemon, không sửa Flowly hay golang-core, không rewrite history, không thêm installer/adapter/symlink, không sửa skill global.

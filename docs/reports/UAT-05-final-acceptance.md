# UAT-05 Final Acceptance Report

**Khuyến nghị** — **CONDITIONAL GO** cho PSS v1.0.0. Điều kiện: người dùng quyết định rõ từng limitation đề xuất và việc xử lý exposure lịch sử (mục 6, 7).  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `2daccde0fbe76d456fc4bbf440989dd3c25eff98`  
**Pilot** — `golang-core` `master` @ `e98c9b7ac1f33b64f1c8e471a6746742443c443e` (đọc chỉ đọc)  
**Release candidate** — commit trên `main` chứa báo cáo này. Hash chính xác được báo trong bàn giao và kiểm chứng bằng `git log -1 -- docs/reports/UAT-05-final-acceptance.md`. Không tạo tag.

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

**Working tree:** quét lần 1 (`git grep`) và lần 2 (Python regex độc lập) không còn path tuyệt đối thuộc home/volume, file URI, UUID, email, hostname. Còn lại chỉ là placeholder (`<HOME>`, `<PILOT_REPO>`, `<REDACTED_*>`), `/tmp/...` minh họa, ID finding `F-01..F-06` không kèm chi tiết, và slug GitHub công khai `anmeo2204/project-skills-system` dùng cho quyền Git. Không tìm thấy credential hay token (mẫu API key, GitHub token, AWS key, private key, bearer). Không cần dừng và báo bảo mật.

**Lịch sử Git (repo PUBLIC, `origin/main` = `2daccde`, 32 commit):** exposure đã xác nhận.

| Loại | Số tệp khớp | Mức độ |
| --- | --- | --- |
| Path home / volume | 48 / 51 | Thấp đến trung bình |
| File URI | 20 | Thấp |
| UUID (session/workspace) | 29 | Thấp |
| Username máy trong path | 57 | Thấp (trùng owner GitHub công khai) |
| Tên repo pilot | 63 | Thấp, vẫn có trong tài liệu hiện hành |
| **Chi tiết finding bảo mật pilot F-01..F-06** | **4** | **Cao nếu pilot chưa khắc phục** |
| Credential / token / email | 0 | Không phát hiện |

Chi tiết: [historical-exposure-assessment.json](evidence/g23-sanitization/historical-exposure-assessment.json). Không rewrite history, không force-push.

## 6. Limitation đề xuất — **chưa được user chấp nhận**

| ID | Limitation | Đề xuất |
| --- | --- | --- |
| L1 | Kiro qua Paseo production dùng V2 + `--trust-tools`, `.agents` discovery hạn chế (G21 CLOSED) | Chấp nhận kèm ghi chú |
| L2 | Kiro autonomous real-task qua Paseo NOT VERIFIED | Chấp nhận hoặc bổ sung kiểm thử sau v1.0.0 |
| L3 | Antigravity catalog protocol chưa capture độc lập (Qualified PASS) | Chấp nhận |
| L4 | Flowly@Kiro ACP V3 chưa rõ nguyên nhân (task Paseo Ecosystem) | Hoãn |
| L5 | G08 Kiro nested CWD (dùng Git root) | Chấp nhận |
| L6 | G09/G10 Antigravity/Cursor Desktop Picker | Hoãn |
| L7 | G11 chỉ đo portability path-B cùng host | Chấp nhận |
| L8 | G12–G14 catalog biến động, conflict ngữ nghĩa, ước lượng token | Chấp nhận |
| L9 | G17–G18 matrix lịch sử, stack markers | Chấp nhận |
| L10 | Exposure lịch sử G23-HIST | Cần quyết định riêng (mục 7) |

Đã bỏ khỏi danh sách: "skills CLI không sao chép LICENSE gốc". Quy ước `.agents/licenses/` đã xử lý và có xác minh pilot.

## 7. Quyết định exposure lịch sử (cần user chọn)

- **A. Chấp nhận.** Không thay đổi.
- **B. Scrub có chọn lọc** 4 tệp chứa chi tiết finding bằng `git filter-repo`, rồi force-push. Cần quyền riêng. Mọi clone, fork và cache GitHub cũ vẫn có thể còn dữ liệu.
- **C. Scrub mọi loại** ở mục 5.

Khuyến nghị: B nếu finding của pilot chưa khắc phục, ngược lại A. Không cần rotate credential.

## 8. Checklist release

- [x] Regression 8/8 PASS
- [x] Working tree sanitized, quét hai lần
- [x] Gap register, STATE, README, FINAL-acceptance đồng bộ
- [x] Pilot license + portability PASS
- [ ] User quyết định L1–L9
- [ ] User quyết định exposure lịch sử (A/B/C)
- [ ] User chấp nhận Final Acceptance
- [ ] Quyền riêng để tạo tag/publish `v1.0.0`

## 9. Khuyến nghị

**CONDITIONAL GO.** Không còn blocker kỹ thuật. Release chỉ cần các quyết định của người dùng ở mục 8. Nếu chi tiết finding bảo mật pilot không được phép công khai, user nên chọn B hoặc C ở mục 7.

## 10. Không thực hiện

Không tag/publish, không đổi Paseo config, không restart daemon, không sửa Flowly hay golang-core, không rewrite history, không thêm installer/adapter/symlink, không sửa skill global.

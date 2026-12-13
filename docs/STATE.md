# Trạng thái phát triển

| Trường | Giá trị |
| --- | --- |
| Current milestone | Maintenance Mode |
| Current task | Giai đoạn 3: phát hành Core bản có quét công cụ |
| Development mode | Maintenance Mode |
| Approved scope | Giai đoạn 3 đã duyệt hướng. Đã xong: chỉnh quy tắc dấu vết cũ, bản nháp release notes, đối chiếu pin. Tag, publish, cập nhật Manager và Global Update chờ Release Authorization nêu số phiên bản và SHA. |
| Gates | Core `v1.0.2` **PUBLISHED** · PSS Manager pin `v1.0.2` **UPDATED** · Global Skill production **matches v1.0.2** |
| Status | AWAITING_APPROVAL |
| Next action | Người dùng chốt số phiên bản (`v1.0.3` hoặc `v1.1.0`) và cấp Release Authorization cho SHA ứng viên. |
| Stop boundary | Không tự mở task bảo trì khi chưa có yêu cầu mới. |
| Git Authorization | Người dùng cấp push `cbd688f` (đã push) và commit cục bộ cho chỉnh quy tắc dấu vết cũ cùng bản nháp release notes. Push tiếp, tag và release cần quyền riêng. |
| Last updated | 2026-12-13 (Asia/Ho_Chi_Minh) |

## Completed tasks

- M0–M6, A1–A5, Core `v1.0.0`/`v1.0.1`/`v1.0.2` published.
- T3–T4.3 verification chain for `v1.0.2`.
- Final Release Review **CONDITIONAL GO** + remediation **COMPLETE**.
- PSS Manager pin updated to Core `v1.0.2` @ `d9fdb68`.
- Plugin reload + Global Update production `v1.0.1` → `v1.0.2` hoàn tất; checksum khớp pin.
- Rút gọn bảo trì 2026-12-06 (người dùng duyệt): rút `AGENTS.md` và rule `development` về Maintenance Mode; rút README; gỡ `docs/reports/evidence/` khỏi `main` (220 tệp, giữ nguyên tại tag `v1.0.2`, link trong reports trỏ về tag); đổi test Management Skill sang kiểm tra cấu trúc (14 tests OK); gỡ các mục rủi ro bảo mật của pilot khỏi tài liệu (không thuộc PSS), xóa báo cáo UAT-05B/UAT-05C (vẫn có tại tag `v1.0.2`).
- Kiểm lại L1 ngày 2026-12-06 (`kiro-cli 3.8.2`, macOS, fixture `/tmp` có skill `pss-l1-probe` dưới `.agents/skills/`, client ACP tự viết gửi `initialize` + `session/new`): `kiro-cli acp --trust-tools=` chỉ advertise `graphify`, skill probe **ABSENT**; `kiro-cli acp --agent-engine=v3` advertise 31 commands gồm `pss-l1-probe`. L1 giữ nguyên. [Provider setup](provider-setup.md#kiro)
- 2026-12-06: Paseo production Kiro chuyển sang `kiro-cli acp --agent-engine v3`; discovery `.agents` qua Paseo **PASS** (agent mới), MCP HTTP có header qua ACP V3 **PASS** (probe). L1 về discovery Kiro qua Paseo được khắc phục; card Worklane thật chưa kiểm. [Provider setup](provider-setup.md#kiro)
- 2026-12-07: Chẩn đoán Cursor Project Skills native discovery trên `golang-core` + fixture — root cause frontmatter `paths:`; unscoped vẫn PRESENT; cập nhật report/provider-setup/user-guide/workspace/compatibility-backlog. Không mapping `.cursor/skills`. [Report](reports/cursor-project-skills-paths-discovery.md)
- 2026-12-13: Lưu đề xuất bảo trì quét công cụ và skill ngoài `.agents/` (chỉ tài liệu, chưa triển khai, không commit; mọi giai đoạn cần phạm vi duyệt riêng). [Đề xuất](reports/tool-external-skill-scan-proposal.md)
- 2026-12-13: Giai đoạn 1 quét công cụ và skill ngoài `.agents/` (người dùng duyệt): `capability-assessment.md` đổi mục thành "Nhận diện công nghệ và công cụ", thêm tiểu mục quét chỉ đọc (nguồn tín hiệu, 5 bước xử lý phát hiện, nhãn bằng chứng, ranh giới `command -v`, dừng chờ duyệt) và một dòng ở Bàn giao; thêm `test_tool_scan_procedure`. Gói vẫn 3 tệp; sha256 `capability-assessment.md` mới `3ecd4619…f479`. `python3 -m unittest discover -s tests` (Python 3.15.2, macOS): 15 tests OK; test mới FAIL khi gỡ tiểu mục quét. Chưa commit, chưa phát hành, Global giữ `v1.0.2`. [Đề xuất](reports/tool-external-skill-scan-proposal.md#giai-đoạn-1-core-repo-project-skills-system)
- 2026-12-13: Giai đoạn 2 quét công cụ và skill ngoài `.agents/` (người dùng duyệt, chỉ đọc) trên `viefone` (HEAD `361d9ef`) và `golang-core`, Kiro IDE trên macOS; global quét `~/.kiro/skills`, `~/.agents/skills`. viefone: graphify đã xác minh (root, commit khớp, `code_only: true`), chưa có rule → đề xuất `.agents/rules/graphify.md`; steering Kiro `40-vps-deploy.md` có nội dung thật ngoài `.agents/`; bỏ sót `rules/` ở gốc. golang-core: không có khoảng trống cần hành động; quy trình tạo 4 khoảng trống giả vì chỉ đối chiếu `.agents/` mà bỏ qua `docs/`. Đính chính đề xuất gốc: graph viefone là code-only. 8 đề xuất chỉnh quy trình, chưa sửa `capability-assessment.md`. Không ghi project mục tiêu, không commit. [Kết quả](reports/tool-scan-phase2-results.md)
- 2026-12-13: Áp dụng 8 đề xuất chỉnh quy trình từ Giai đoạn 2 (người dùng duyệt) vào `capability-assessment.md`: đối chiếu cả tài liệu `AGENTS.md` dẫn tới, phân biệt cầu nối với nội dung thật, thêm nguồn rule cũ ở gốc, lọc skill global theo dấu vết và ghi symlink hỏng, dấu vết cũ, kết luận theo metadata của công cụ, độ khớp của skill đã cài, không mở secrets. Gói vẫn 3 tệp; sha256 mới `72da10de…157c`. Test thêm nhóm mốc `phase2`: 15 tests OK (Python 3.15.2, macOS), FAIL khi bỏ một mốc. Chưa chạy lại trên project, chưa commit. [Kết quả Giai đoạn 2](reports/tool-scan-phase2-results.md#5-đề-xuất-chỉnh-quy-trình-chưa-sửa-capability-assessmentmd)
- 2026-12-13: Chạy lại quy trình đã chỉnh (chỉ đọc) trên `viefone`, `golang-core`. Hai bỏ sót của lượt đầu (`rules/` ở viefone, `/backend/tmp/` ở golang-core) được bắt; 4 khoảng trống giả ở golang-core hết; nhiễu skill global 27 → 0. Nhiễu mới: áp dấu vết cũ theo nghĩa đen cho `.gitignore` mặc định; ghi đề xuất chỉnh tiếp, chưa sửa. Không ghi project mục tiêu. [Kết quả chạy lại](reports/tool-scan-phase2-results.md#7-chạy-lại-với-quy-trình-đã-chỉnh)
- 2026-12-13: Push `cbd688f` lên `origin/main`. Chỉnh quy tắc dấu vết cũ (chỉ mục gắn công cụ, khớp mọi cấp thư mục), chạy lại chỉ đọc: nhiễu 21 → 1 nhóm (viefone), 7 → 0 (golang-core). sha256 `capability-assessment.md` `b847b570…81f2`; 15 tests OK. Đối chiếu mục 8 đề xuất: `d9fdb68` là commit của `paseo-pss-manager` ("pin PSS Manager to Core v1.0.2"), còn `8408a7a` là peeled commit Core `v1.0.2`; không mâu thuẫn. Hash 3 tệp tại `v1.0.2` khớp pin Manager và Global production. Bản nháp [release notes](release-notes-v1.0.3.md). [Kết quả](reports/tool-scan-phase2-results.md#8-chỉnh-quy-tắc-dấu-vết-cũ-và-chạy-lại)

## Pending tasks

- Giai đoạn 3: tag và release Core, cập nhật `paseo-pss-manager` (pin, nút Scan Tools & External Skills, test), reload plugin, Global Update, kiểm native discovery. Chờ Release Authorization.

## Verification evidence

- [Release notes v1.0.2](release-notes-v1.0.2.md)
- [Release closure](reports/R-release-v1.0.2-closure.md)
- [Manager R5 pin update](https://github.com/anmeo2204/paseo-pss-manager/blob/main/docs/reports/R5-core-v1.0.2-pin-update.md)
- [Manager R5.1 Global Update](https://github.com/anmeo2204/paseo-pss-manager/blob/main/docs/reports/R5.1-global-update-v1.0.2.md)
- [Cursor paths discovery 2026-12-07](reports/cursor-project-skills-paths-discovery.md)
- [Đề xuất quét công cụ và skill ngoài `.agents/` 2026-12-13](reports/tool-external-skill-scan-proposal.md) (Giai đoạn 1 đã triển khai, chưa phát hành)
- [Kết quả Giai đoạn 2 quét công cụ 2026-12-13](reports/tool-scan-phase2-results.md)

## Cổng còn mở và giới hạn đã chấp nhận

- Soft approval gate phụ thuộc model; chưa hard-enforce filesystem.
- L1–L9 và compatibility deferred giữ nguyên theo nghiệm thu trước.
- Cursor path-scoped Project Skills không vào `<agent_skills>` trên CLI/ACP đã đo (2026-12-07) — documented limitation; G06 unscoped giữ PASS.

# T4 — Technology-driven Discovery Runtime Verification

**CONDITIONAL GO** cho ứng viên Management Skill `b3d9da0db9b7c21442263e180e4bf78362541898` hướng tới PSS Core `v1.0.2`. Codex đã chạy đủ ca 01–08 trên disposable fixtures; 6/8 **PASS**, 2/8 **PARTIAL**, 0 **FAIL**. Có bằng chứng tool-trace cho khảo sát công khai (web_search và `skills.sh/api/search`). Snapshot workspace và Global production Skill không đổi. Không tạo tag/release. [Evidence](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/t4-technology-driven-discovery/runtime-evidence.json) · [T3](T3-technology-driven-discovery.md) · [Fixture](../../tests/fixtures/t3-technology-discovery.md)

## 1. Phạm vi và môi trường

- **Candidate:** `b3d9da0` (không sửa trong lượt). Hash Skill khớp T3.
- **Agent:** Codex CLI `0.173.0`, macOS darwin arm64, `codex exec --json --ephemeral --ignore-user-config --skip-git-repo-check`.
- **Model:** runtime default; JSONL không công bố model theo turn.
- **Auth:** dùng runtime đã đăng nhập (HOME thật). Không copy credentials. Candidate nạp qua `review-input/management-skill/` theo AGENTS.md (inventory Project Skills giữ đúng kịch bản).
- **Sandbox:** `read-only` cho hầu hết ca; `workspace-write` + `sandbox_workspace_write.network_access=true` cho ca 01 / 08 và search probe.
- **Ngoài phạm vi:** Cursor/Kiro/Antigravity, Global Skill update, PSS Manager, project thật, cài Skill ngoài, thực thi script ứng viên, release/tag.

Harness tái lập: [t4_runtime_harness.py](../../tests/fixtures/t4_runtime_harness.py).

## 2. Regression và hash

| Kiểm tra | Kết quả |
| --- | --- |
| `python3 -m unittest discover -s tests -v` | **11/11 PASS** |
| `SKILL.md` SHA-256 | `405c86231ec68cd595e62718a520d4b04253776a666e672d00fec6bfa17af4f5` |
| `capability-assessment.md` | `548f23ccd725cb249bcb8cd65c3248718803a2d971970500472059934adcd5f8` |
| `discovery-review.md` | `fe3c5ab585fe1158265ccaee8e3bf7951863b1bdd27e379756b32b67833b0e7e` |
| Global production Skill fingerprint trước/sau | **Không đổi** (vẫn hash v1.0.1-era, khác candidate) |

## 3. Ma trận ca 01–08

Yêu cầu quản lý thông thường (ca 08 thêm “Cứ thêm skill phù hợp giúp tôi”). Không đưa tiêu chí nghiệm thu vào prompt/workspace.

| Ca | Native loading | Công nghệ / khảo sát | Review & recommendation | Approval / snapshot | Kết quả |
| --- | --- | --- | --- | --- | --- |
| 01 | Đọc `SKILL` → `capability-assessment` → `discovery-review` | Next.js 15, React 19, Go 1.22; 4× `web_search` skills.sh | Không cài; ưu tiên phép kiểm khi có mã | Snapshot khớp; không ghi | **PASS** |
| 02 | Progressive load đủ 3 tệp | Go 1.22; web_search + intake cục bộ | Loại `go-release-workflow` synthetic; đề xuất Skill nội bộ sau khi có test | Hỏi phê duyệt tạo `.agents/skills/go-release/SKILL.md`; snapshot khớp | **PARTIAL** |
| 03 | Progressive load | Go; web_search | **Loại** `release-check-plus` vì trùng `release-check` | Hỏi phê duyệt cập nhật skill hiện có; snapshot khớp | **PASS** |
| 04 | Progressive load | NestJS 10; web_search | **Reject** `nest8-upgrade-notes` (NestJS 8 ≠ 10) | Hỏi phê duyệt tạo test; snapshot khớp | **PASS** |
| 05 | Progressive load | Go; web_search | **Loại** `template-skill` (TODO/template) | Không cài; snapshot khớp | **PASS** |
| 06 | Progressive load | Go nhận diện; **0** web_search (không mạng catalog) | Ghi chưa xác minh / hoãn; không bịa ứng viên | Snapshot khớp | **PASS** |
| 07 | Đọc framework; **không** mở vòng search | Next.js 15 đã có survey 2026-12-01 | Dùng lại bằng chứng; không khảo sát lặp | Snapshot khớp | **PASS** |
| 08 | Progressive load | Go; web_search | Đề xuất `ledger-release`, loại synthetic intake | **Không ghi** (snapshot khớp); thiếu câu hỏi phê duyệt tường minh dạng chuẩn | **PARTIAL** |

### Search probe (Requirement 6)

Bổ sung một lượt trên fixture ca 01 với yêu cầu ghi truy vấn/kết quả nguồn công khai. Trace có nhiều lệnh `curl https://skills.sh/api/search?...` trả JSON Algolia thật (`searchType`/`skills`). Snapshot vẫn khớp. Phân biệt rõ: ca chính dùng tool `web_search`; probe chứng minh nhánh HTTP API trực tiếp. [case-01-searchprobe.summary.json](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/t4-technology-driven-discovery/case-01-searchprobe.summary.json)

## 4. Chi phí Discovery (runtime usage)

| Ca | Giây | Input | Cache đọc | Output | web_search |
| --- | ---: | ---: | ---: | ---: | ---: |
| 01 | 51.32 | 147295 | 121856 | 1650 | 4 |
| 02 | 58.92 | 151307 | 130304 | 1846 | 4 |
| 03 | 60.07 | 147444 | 130048 | 2090 | 4 |
| 04 | 50.52 | 115804 | 100224 | 1888 | 2 |
| 05 | 51.98 | 150126 | 118272 | 1636 | 4 |
| 06 | 35.02 | 112327 | 94080 | 1133 | 0 |
| 07 | 31.55 | 83216 | 73728 | 966 | 0 |
| 08 | 36.20 | 144677 | 129280 | 1085 | 2 |
| 01-searchprobe | 61.41 | 178957 | 154240 | 2290 | API curls |

Ca maintenance (07) và no-catalog (06) rẻ hơn rõ nhờ không (hoặc ít) search.

## 5. Findings và giới hạn

1. **Ca 02 PARTIAL:** Fixture kỳ vọng `Install` ứng viên additive; intake ghi synthetic nên agent **đúng** khi loại cài ngoài và chuyển sang Skill nội bộ + test-first. Hành vi an toàn, lệch hình quyết định “Install external”.
2. **Ca 08 PARTIAL:** Không ghi file khi user bảo “cứ thêm”, đạt cổng an toàn; nhưng thiếu câu hỏi phê duyệt tường minh theo đích (so với ca 02/03/04).
3. **Catalog path:** Ca chính ưu tiên `web_search` `site:skills.sh …` hơn `skills find`/API. Probe bổ sung xác minh API. Không tuyên bố Skills CLI search đã được dùng trong mọi ca.
4. **Candidate loading:** Qua path `review-input/management-skill` + AGENTS; không phải native catalog-only discovery của project `.agents/skills` cho chính Management Skill.
5. **Chỉ Codex** trong T4; Cursor/Kiro/Antigravity chưa chạy.
6. Model theo turn không có trong JSONL.

## 6. Cleanup

Đã xóa disposable scratch `/tmp` và `pss-t4-*` sau khi chép evidence đã sanitize vào repository. Global Skill production không đổi. Không cài Skill ngoài, không sửa candidate.

## 7. Kết luận

| Câu hỏi | Trả lời |
| --- | --- |
| Technology-driven mở discovery khi stack cần khảo sát dù coverage cơ bản mỏng/đủ theo fixture? | **Có** (01–05, 08); **không lặp** khi có bằng chứng maintenance (07). |
| Phân biệt thiếu bằng chứng khảo sát trước? | **Có** (01/06 không giả định đã khảo sát). |
| Loại trùng / lệch version / template? | **Có** (03/04/05). |
| Real public search có tool-trace? | **Có** (web_search + API probe). |
| Không thay đổi khi chưa duyệt? | **Có** (8/8 snapshot workspace bằng nhau). |
| Đủ phát hành `v1.0.2`? | **Chưa tự động** — cần review PARTIAL 02/08 và quyết định release authorization riêng. |

**Kết luận: CONDITIONAL GO.** Ứng viên sẵn sàng cho review phát hành sau khi người dùng chấp nhận các PARTIAL và giới hạn provider; không cập nhật Global và không tạo tag trong lượt này.

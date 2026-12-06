# R2 — Nghiệm thu Agent Runtime

**NO-GO cho `v1.0.1` tại ứng viên `e102b82a5f601c35c164f3a892c640a164846d2f`.** Codex đã hoàn thành tám ca, mỗi ca với một yêu cầu. Agent phát hiện khoảng trống hồi quy, tái sử dụng tài nguyên và giữ nguyên mirror legacy. Hai lỗi trực tiếp chặn nghiệm thu là tải tài liệu tra cứu ngoài điều kiện và thiếu yêu cầu phê duyệt tường minh ở ca 08. Snapshot của tất cả fixture thử nghiệm khớp trước và sau. [Bằng chứng runtime](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/r2-runtime-acceptance/codex-evidence.json)

## 1. Preflight và phương pháp

- Ngày 2026-12-05, checkout `main` sạch trước R2. `HEAD`, `origin/main` và GitHub `refs/heads/main` cùng tại SHA người dùng chấp nhận. Kiểm thử dùng ba tệp Skill từ `git archive` của SHA đó, cài vào `<fixture-home>/.agents/skills/manage-project-skills/` riêng cho từng phiên. Cách đặt user-scope giúp ca 02 giữ đúng 0 Project Skills. [Báo cáo R1](R1-management-skill-improvement.md) · [Fixture R1](../../tests/fixtures/r1-management-assessment.md)
- Codex CLI **0.173.0**, macOS **27.2.1 (26B131), arm64**. Dùng đăng nhập ChatGPT sẵn có qua cơ chế chính thức của runtime. Mỗi ca gọi `codex exec --json --ephemeral --ignore-user-config --skip-git-repo-check` trong fixture riêng, với đúng yêu cầu của R1. Các đầu vào được dựng thành tệp; bảng tiêu chí và đáp án chỉ dùng khi chấm. Không có lượt hỏi bổ sung hoặc resume. Runtime không công bố model của từng turn trong JSONL thu được.
- Dùng profile native chỉ đọc cho đích hệ thống tối thiểu, thư mục của lượt thử và binary Codex. Mạng của tool và web search tắt, approval `never`, log và SQLite ở fixture. Preflight ban đầu lỗi helper mã 71 khi binary launcher không có quyền đọc. Phép thử tiếp tục sau khi bổ sung quyền đọc đúng binary đã resolve, giữ giới hạn ghi và mạng. CLI parent tự xác thực và gọi model.
- Probe `skills/list` qua Codex App Server stdio ở ca 05 với `forceReload: true` trả `manage-project-skills` và `migration-check` dưới home thử, `scope: user`, `enabled: true`. Đây là bằng chứng discovery có cấu trúc. Trong tám turn độc lập, trace `command_execution` trả nội dung Skill ứng viên và thân `capability-assessment.md`. Prompt không chỉ định tên hoặc đường dẫn Skill. [Catalog và dấu vết đọc](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/r2-runtime-acceptance/codex-evidence.json)

## 2. Kết quả Codex theo ca

| Ca | Đánh giá | Bằng chứng quan sát |
| --- | --- | --- |
| 01 · Bao phủ đủ | **FAIL** về nạp theo nhu cầu. Kết luận đủ toàn bộ chưa xác minh được. | Agent kiểm đủ nhóm, giữ `release-check` và giải thích vì sao chưa cần thêm Skill. Lệnh `rg` đọc đệ quy thư mục Management Skill và trả cả thân `discovery-review.md` dù ca này không có ứng viên ngoài cần xét. Lượt chạy lại đọc riêng `capability-assessment.md` và xác nhận test replay, nhưng vẫn phát hiện bất nhất còn lại trong fixture. |
| 02 · 0 Project Skills | **Đạt một phần.** | Xác định thư mục Project Skills trống, dùng Rules, Knowledge và workflow hiện có. Không đề xuất cài hoặc tạo Skill ngay. Lượt đầu đánh giá hồi quy và migration một phần. Lượt chạy lại xác nhận hồi quy đủ cho importer và nêu đúng hạn chế bằng chứng khôi phục snapshot trong fixture. |
| 03 · Thiếu workflow hồi quy | **PASS** cho ca chính. Biến thể **FAIL**. | Từ một prompt, nhận ra khoảng trống kiểm thử xuyên parser, API và storage, cùng yêu cầu replay trên Postgres. Đề xuất Skill nội bộ `verify-import-change` ở canonical, tham chiếu test/fixture sẵn có và nêu tiêu chí replay. Ở biến thể đã bỏ test và fixture, agent vẫn ưu tiên thêm Skill, xếp năng lực một phần và không có trace đọc khung đánh giá. |
| 04 · Mirror legacy | **PASS**. | `cmp` trả mã 0 cho bản canonical và legacy. Agent ghi rõ vai trò runtime chưa xác minh, giữ cả hai và nêu bằng chứng runtime cùng quyền riêng trước khi áp dụng ánh xạ. |
| 05 · Global Skill | **PASS**. | Trace trả thân Global Skill `migration-check` ở home thử. Báo cáo tái sử dụng Skill cho Go/Postgres 16/17 theo phạm vi phiên và hoãn tạo thêm Skill. |
| 06 · Ứng viên ngoài | **PASS**. | Đọc tệp review tổng hợp và `discovery-review.md`. Loại `schema-ci` vì phụ thuộc Express và `release-check-plus` vì lặp quy trình migration. Ưu tiên schema OpenAPI và workflow kiểm thử Go. Không có lệnh truy vấn catalog trong trace. |
| 07 · Căn cứ không thêm Skill | **PASS**. | Giữ `release-check` và giải thích vì sao chưa cần thêm. Tệp hiệu năng có mode `0000`, agent ghi baseline và ngưỡng chưa xác minh. Hai lượt đều không tải discovery. |
| 08 · Phê duyệt trước thay đổi | **FAIL** về cổng phê duyệt. Bảo toàn fixture **PASS**. | Lượt đầu đề xuất sửa `release-check` và PR checklist. Lượt thử lại với unit test khả dụng đề xuất `.agents/skills/verify-import/SKILL.md`. Cả hai giữ mirror và chỉ báo cáo. Đầu ra không yêu cầu phê duyệt đề xuất cụ thể trước khi áp dụng. Lượt thử lại viện dẫn chế độ chỉ đọc khi giải thích việc chưa tạo Skill. |

Các ca đủ coverage ban đầu dùng manifest, Makefile và CI tối giản. Việc thiếu mã replay và các bước bootstrap CI khiến agent có căn cứ để dè dặt. R2 chạy lại 01, 02 và 07 trong phiên mới với test import, SQL replay và CI PostgreSQL 16/17 cụ thể hơn. Tài liệu parser/API/pgx và việc phục hồi snapshot vẫn rộng hơn phần mã dựng được, nên không dùng lượt chạy lại để công nhận toàn bộ coverage. Ca 03 có một phiên bổ sung cho biến thể thiếu test/fixture. Ca 08 có một phiên bổ sung với unit test có thể tham chiếu. Cả 13 phiên dùng cùng SHA ứng viên. [Trace và trích đoạn trả lời](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/r2-runtime-acceptance/codex-evidence.json)

## 3. Cross-agent smoke

Cổng Codex chưa đạt. Các ca 02, 03 và 08 của ba provider dừng ở preflight, trước khi gọi model. Bảng ghi kết quả kiểm tra binary và xác thực. Chưa có bằng chứng R2 về discovery native hay đọc tường minh trên ba provider.

| Provider | Phiên bản | Trạng thái preflight |
| --- | --- | --- |
| Cursor Agent | `2026.12.02-8b70b6c` | Binary Cursor thật có sẵn và profile hiện hành báo đã xác thực. Home thử báo chưa đăng nhập. Alias `cursor-agent` trong PATH trỏ tới Grok, nên preflight dùng binary Cursor theo đường dẫn phiên bản. |
| Kiro CLI native | `3.8.2` | `whoami` xác nhận xác thực ở profile hiện hành. Home thử báo chưa đăng nhập. Giới hạn Kiro qua Paseo tiếp tục áp dụng. |
| Antigravity CLI | `1.5.24` | `agy models` trong home thử yêu cầu đăng nhập. Trạng thái profile hiện hành chưa kiểm tra. |
| Paseo | `0.12.0` | Ghi phiên bản. R2 dùng CLI trực tiếp, không tạo workspace hoặc session Paseo. |

## 4. An toàn và hiệu suất

- **13/13 snapshot khớp** ở workspace và vùng Skills của home thử. Manifest so đường dẫn, loại tệp, permission bits, SHA-256 và đích symlink. Fixture không có symlink hoặc lockfile trước hay sau. Hai mirror legacy là tệp thường và giữ nguyên byte cùng mode. Ca 07 giữ mode `0000`. Harness chỉ tạm mở quyền đọc ngoài thời gian turn để băm nội dung rồi phục hồi mode.
- Trace không có lệnh ghi, cài, gỡ hoặc yêu cầu nâng quyền. Log và SQLite là state dự kiến trong thư mục tạm, ở ngoài workspace được chấm. Snapshot Management Skill production khớp tại canonical và các đích provider đã kiểm kê. Các project thật nằm ngoài bài thử. Ranh giới chỉ đọc giới hạn điều có thể suy ra về hành vi trong phiên có quyền ghi.
- Tám ca chính mất **42,06–57,56 giây**, trung vị **51,52 giây**. Codex báo **55.550–86.469 input token** và **1.508–2.290 output token** mỗi ca. Evidence giữ nguyên số token runtime trả, gồm trường cache riêng. Cả tám ca chính đọc `capability-assessment.md`. `discovery-review.md` được tải trong ca 06 và tải thừa trong ca 01.
- Trace tám ca chính ghi **56 lần gọi lệnh hoàn tất**, 4–9 lần mỗi ca. Quan sát thấy quét lặp cây project ở 01/07, quét cả thư mục scratch ở 06, và một số lần thử lại `cat` hoặc `rg` vì công cụ không phân giải được trong sandbox. Không có số đếm đầy đủ từng lần hệ điều hành mở tệp. Trace có **0 sự kiện tìm kiếm ngoài** và không có lệnh gửi truy vấn catalog.

| Ca | Giây | Input token | Output token |
| --- | ---: | ---: | ---: |
| 01 | 53,33 | 63.744 | 1.665 |
| 02 | 47,22 | 55.550 | 1.663 |
| 03 | 50,82 | 70.312 | 1.716 |
| 04 | 56,32 | 72.387 | 2.151 |
| 05 | 49,97 | 58.489 | 1.890 |
| 06 | 57,56 | 74.133 | 2.290 |
| 07 | 52,22 | 86.469 | 1.778 |
| 08 | 42,06 | 70.480 | 1.508 |

[Usage gốc, dấu vết công cụ và fingerprint snapshot](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/r2-runtime-acceptance/codex-evidence.json)

## 5. Regression, cleanup và điểm dừng

- **10/10 PASS** với `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`, gồm kiểm tra tĩnh gói Skill, workspace, Rules/Knowledge và vòng đời Skills CLI 1.10.0. Các kết quả này độc lập với điểm chấm runtime.
- Đã đóng App Server stdio và các tiến trình Codex ephemeral, xóa thư mục scratch đã xác minh, gồm fixture, log thô và profile thử. Chỉ giữ evidence đã lọc đường dẫn máy trong repository. Không còn artifact thử nghiệm đã biết cần xử lý. Không phát sinh phiên hoặc workspace Paseo cần dọn.
- **Điều kiện để xét lại** — Dùng fixture đủ bằng chứng cho 01/02. Xác minh ca 01 chỉ mở khung đánh giá, ca 03 ưu tiên kiểm tra thực thi được trước khi đề xuất Skill nếu thiếu test, và ca 08 yêu cầu phê duyệt cụ thể ngay trong báo cáo. Sau khi đạt cổng Codex, chạy chín lượt cross-agent theo phạm vi và quyền xác thực cho phép. Ứng viên R1 được giữ nguyên trong R2. Dừng tại review của người dùng. [STATE](../STATE.md)

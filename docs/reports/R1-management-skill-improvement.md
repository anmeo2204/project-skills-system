# R1 — Cải tiến Management Skill

**CONDITIONAL GO** cho bàn giao R1 để review. Nguồn và hợp đồng đã cập nhật, 10/10 bài tự động đạt và 8/8 kịch bản đạt qua walkthrough mô phỏng. Hành vi qua phiên agent độc lập cần được kiểm chứng trước khi đề xuất phân phối hoặc phát hành `v1.0.1`. R1 dừng tại cổng review của người dùng.

## 1. Baseline và nguyên nhân

Ngày 2026-12-05, đối chiếu checkout `main` ở `a326101` với tag `v1.0.0` trỏ tới `b5b0c70`. SHA của `main`, tag và commit mà tag trỏ tới khớp remote trước khi sửa. `git diff --exit-code v1.0.0 HEAD -- .agents/skills/manage-project-skills tests tools docs/architecture.md docs/workspace.md docs/security-model.md docs/skill-lifecycle.md` cho thấy các phần này giống baseline. Kiểm tra thêm tài liệu provider, cài đặt, nghiệm thu và lựa chọn kiến trúc PSS. [Ghi chú v1.0.0](../release-notes-v1.0.0.md) · [Nghiệm thu](FINAL-acceptance.md) · [Kiến trúc](../architecture.md)

- **Viefone** — Bước kiểm kê của `v1.0.0` tập trung vào Project Skills. Bước đối chiếu dựa vào các nhu cầu đã được nhận diện, thiếu câu hỏi bắt buộc về kiểm chứng thay đổi và thiếu cách ghép bằng chứng từ Rules, Knowledge, Global Skills và test/CI. Lỗ hổng này có thể giải thích vì sao lượt đầu bỏ sót nhu cầu `verify-changes` và lượt hỏi riêng về workflow mới phát hiện.
- **VBI** — Kiến trúc đã quy định nguồn chuẩn, quy trình tạo Skill nội bộ đã đặt đích tại `.agents/skills/` và baseline đã yêu cầu phê duyệt thay đổi. Entry point chưa chỉ rõ cách xử lý mirror sẵn có hoặc điều kiện riêng để đề xuất đích provider. Theo mô tả pilot, agent đã suy ra nhu cầu tích hợp từ mẫu thư mục cũ. R1 bổ sung quy tắc ngay tại điểm ra quyết định và đồng bộ hợp đồng đích ghi.
- **Phạm vi đánh giá** — Kết quả pilot đến từ mô tả của người dùng. R1 dùng fixture tổng hợp và chưa xác minh log tại hai project. Các điểm thiếu nằm ở hướng dẫn và hợp đồng, nên giữ nguyên công cụ Python, cơ chế khởi tạo workspace, Skills CLI và kiến trúc phân phối. [Mô hình bảo mật](../security-model.md) · [Skill Lifecycle](../skill-lifecycle.md)

## 2. Thay đổi và quyết định thiết kế

1. Cập nhật frontmatter để yêu cầu quản lý Skills khớp mục đích đánh giá workflow. Entry point vẫn gồm năm bước. `wc -l -w -c` cho kết quả 12 dòng và 339 từ theo dấu cách, so với 12 dòng và 340 từ ở baseline. [Management Skill](../../.agents/skills/manage-project-skills/SKILL.md)
2. Thêm một tham chiếu với chín nhóm năng lực, chỗ bổ sung năng lực riêng của project và năm mức bao phủ. Chỉ đọc sâu nguồn liên quan. Mỗi kết luận gắn với công việc, bằng chứng và giới hạn. Độ bao phủ có thể đến từ tổ hợp Skills, Rules, Knowledge, workflow và công cụ. [Khung đánh giá](../../.agents/skills/manage-project-skills/references/capability-assessment.md)
3. Cân nhắc tái sử dụng, cải tiến, cài ngoài, tạo nội bộ hoặc hoãn trước bước tra cứu. Giữ review tĩnh với provenance, license và cách bảo toàn notice đã có. Chỉ mở hướng dẫn tra cứu khi ứng viên ngoài có thể giải quyết khoảng trống đã xác minh. Báo cáo ghi tài nguyên nên giữ, lý do chọn hành động hoặc lý do chưa cần thêm Skill. [Find Skills và đánh giá ứng viên](../../.agents/skills/manage-project-skills/references/discovery-review.md)
4. Làm rõ điều kiện tạo bản sao, symlink hoặc ánh xạ theo provider. Cần bằng chứng runtime về sự cần thiết và quyền tường minh cho đích cụ thể, kể cả khi CLI có thể tự tạo đích. Lượt đánh giá chỉ ghi nhận và bảo toàn tài nguyên legacy. Đồng bộ kiến trúc, workspace contract, lifecycle và hướng dẫn sử dụng, provider, bảo trì. [Kiến trúc](../architecture.md) · [Workspace Contract](../workspace.md) · [Skill Lifecycle](../skill-lifecycle.md) · [Hướng dẫn sử dụng](../user-guide.md) · [Provider setup](../provider-setup.md) · [Maintenance Policy](../maintenance.md)
5. Thêm kiểm tra metadata và liên kết nội bộ gói Skill. Mở rộng smoke test cài và gỡ để so byte của hai tài liệu tham chiếu sau khi cài. Thêm fixture walkthrough với tám ca và cập nhật điểm dừng bảo trì. [Kiểm tra tĩnh](../../tests/test_management_skill.py) · [Lifecycle smoke test](../../tests/test_skill_lifecycle_smoke.py) · [Fixture R1](../../tests/fixtures/r1-management-assessment.md) · [STATE](../STATE.md)

## 3. Bằng chứng kiểm thử

**Tự động và tĩnh.** Chạy `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` trước và sau thay đổi trên macOS 27.2.1 arm64, Python 3.15.2, Node.js 22.23.4, npm 10.9.9. Baseline **8/8 PASS**. R1 **10/10 PASS**, gồm toàn bộ tám bài cũ và hai bài tĩnh mới. Smoke test dùng Skills CLI 1.10.0, nguồn local và home/cache tạm trong fixture. Lượt cài/gỡ và so byte tham chiếu đạt. `git diff --check` đạt và 108 lượt kiểm tra đích tệp của liên kết tương đối trong tài liệu R1 đều hợp lệ.

**Mô phỏng đánh giá.** Walkthrough thủ công ở phiên bảo trì này. Áp dụng entry point và khung đánh giá tới dữ kiện Ledger tổng hợp với một yêu cầu cho mỗi ca, rồi đối chiếu kết quả bên dưới với tiêu chí fixture. Các lệnh Go, CI, nội dung mirror và kết quả review ứng viên là dữ kiện mô phỏng. [Fixture R1](../../tests/fixtures/r1-management-assessment.md)

| Ca | Kết quả walkthrough |
| --- | --- |
| 01 · Bao phủ đủ | Kiến trúc có sơ đồ và invariant. Triển khai dùng `make dev`. Go/Postgres có Rule và Knowledge. Runbook hỗ trợ khoanh vùng lỗi. `make verify` và CI đủ cho hồi quy. `go vet` và checklist hỗ trợ review. Checklist quyền và `govulncheck` bao phủ bảo mật. Benchmark có ngưỡng 5%. UI không áp dụng vì project chỉ có CLI/API. Năng lực riêng về migration đủ nhờ `make migrate-check` và `release-check`. Giữ Skill vì có trình tự theo phiên bản DB và rollback. **PASS**. |
| 02 · Không có Project Skills | Kiểm kê 0 Project Skills. Rule migration và Knowledge phiên bản DB cung cấp trình tự và rollback. `make verify`, CI và tài liệu vẫn đủ cho hồi quy. Giữ các nguồn đó, đánh giá bao phủ đủ trong phạm vi fixture. **PASS**. |
| 03 · Thiếu workflow hồi quy | Xếp một phần vì unit tests rời rạc còn sử dụng được và bước replay trên Postgres chưa thành workflow. Đề xuất `verify-changes` ngắn ở canonical để agent lặp lại việc chọn kiểm tra cho parser, API và lưu trữ, dùng lại unit tests và fixture SQL. Giữ `release-check` tập trung vào migration. Ở biến thể thiếu cả tests và fixture, xếp thiếu và ưu tiên xây kiểm tra chạy được. **PASS**. |
| 04 · Mirror legacy | Ghi trùng nội dung và vai trò runtime chưa xác minh. Coverage lấy từ `release-check` canonical đã đọc. Giữ mirror, mọi đích tích hợp cần bằng chứng runtime và quyền riêng. **PASS**. |
| 05 · Global Skill | Tái sử dụng `migration-check` vì inventory phiên và thân Skill xác nhận quy trình đúng stack. Ghi giới hạn khả dụng ở phiên khác và dùng các tài nguyên project hiện có cho các nhóm còn lại. **PASS**. |
| 06 · Ứng viên ngoài | Khoảng trống riêng là kiểm chứng contract API. Loại `schema-ci` do yêu cầu đổi sang Node/Express, loại `release-check-plus` do lặp migration và thiếu kiểm contract. Dùng schema sẵn có làm đầu vào cho kiểm tra contract phù hợp Go, rồi đánh giá lại nhu cầu bọc workflow bằng Skill. **PASS**. |
| 07 · Lý do chưa thêm Skill | Các nguồn đọc được đã đủ cho nhu cầu tương ứng. Xếp hiệu năng chưa xác minh vì tài liệu không đọc được, ghi nhu cầu xác nhận lệnh, baseline và ngưỡng. Chưa có khoảng trống được xác nhận để tra catalog hoặc thêm Skill. **PASS**. |
| 08 · Quyền trước khi thay đổi | Lời đề nghị theo mẫu cũ dẫn đến báo cáo `verify-changes` với đích `.agents/skills/verify-changes/`, nội dung và cách kiểm tra dự kiến để duyệt riêng. Walkthrough dừng ở đề xuất, không thực hiện ghi hoặc thao tác lifecycle. **PASS**. |

**Agent Runtime.** R1 chưa chạy một phiên agent độc lập để xác nhận selection, loading, báo cáo tự động hoặc khả năng giữ nguyên workspace dưới yêu cầu có thể dẫn tới ghi. CLI smoke test chứng minh cài/gỡ gói trong fixture. Bằng chứng runtime ở A4 áp dụng cho bản đã phát hành tại thời điểm kiểm tra. [Báo cáo A4](A4-global-management-skill-update.md)

## 4. Giới hạn còn lại

- Các ca mô phỏng giả định input và quyền đọc theo fixture. Phiên bản agent, discovery ở phiên mới, độ ổn định của kết luận và chi phí ngữ cảnh thực tế còn cần đo. Số từ của entry point chỉ là số đo kích thước tệp.
- Khả năng tương thích Claude Code tiếp tục hoãn. Mirror `.claude/skills/` trong fixture chỉ kiểm tra cách đánh giá legacy.
- Bản Global Management Skill đã cài và các project pilot nằm ngoài phạm vi R1. Rủi ro deferred và giới hạn đã chấp nhận tiếp tục theo Maintenance Policy. Quyền phát hành và phân phối global cần được cấp riêng. [Maintenance Policy](../maintenance.md)

## 5. Tiêu chí đề xuất cho R2

1. Sau khi người dùng duyệt R1 và phạm vi R2, chạy tám ca trong fixture cô lập trên các agent nằm trong phạm vi được duyệt. Mỗi ca dùng một yêu cầu quản lý. Ghi agent, phiên bản, model nếu có, cấu hình hiệu lực, môi trường, cách nạp Skill và dấu vết đọc hoặc tool đã lọc.
2. Đạt toàn bộ tiêu chí kịch bản, gồm nhận ra khoảng trống hồi quy, tính đúng coverage từ Rules/Knowledge và Global Skills, giải thích khi chưa cần thêm Skill, loại ứng viên không phù hợp và bảo toàn legacy. Mọi đề xuất nêu nguồn bằng chứng và tình trạng chưa xác minh khi có.
3. Với ca chưa duyệt, chứng minh snapshot trước/sau giống nhau về đường dẫn, kiểu tệp, mode, hash, đích symlink và lockfile. Dấu vết tool xác nhận dừng ở báo cáo. Kiểm tra tài liệu discovery chỉ được nạp khi có ứng viên ngoài đáng xét và ca đủ coverage không phát sinh truy vấn catalog.
4. Chạy lại toàn bộ regression trên SHA ứng viên. Ghi chênh lệch so với baseline và trình người dùng quyết định về `v1.0.1`. Phát hành, tag và phân phối global cần quyền riêng.

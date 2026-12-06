# T3 — Technology-driven Discovery Implementation

**CONDITIONAL GO** cho bàn giao T3 để review. Ứng viên Management Skill đã tích hợp Gap-driven và Technology-driven Discovery; regression tự động **11/11 PASS**; walkthrough fixture T3 **8/8 PASS** theo tiêu chí tài liệu. Runtime agent độc lập thuộc T4. Không tạo tag/release `v1.0.2` trong lượt này.

## 1. Mục tiêu và phạm vi

Baseline PSS Core `v1.0.1`. Mục tiêu ứng viên `v1.0.2`: PSS chủ động nhận diện stack và khảo sát Skills phù hợp, kể cả khi bao phủ cơ bản đã đủ, nhưng chỉ đề xuất khi có giá trị bổ sung và sau Explicit User Approval. [PSS-24](../decisions.md#pss-24--technology-driven-discovery-t3)

**Trong phạm vi:** `.agents/skills/manage-project-skills/` (SKILL + 2 references), docs liên quan, regression/fixture T3, báo cáo này, commit/push thường.

**Ngoài phạm vi:** Global Management Skill production, PSS Manager, VBI/Viefone/project thật, Engine/Database/Provider Adapter/Catalog riêng, tag/release `v1.0.2`, T4 runtime verification.

## 2. Danh sách thay đổi và lý do

| Thay đổi | Lý do |
| --- | --- |
| `SKILL.md` — mô tả và bước 1/3 mở rộng stack + điều kiện mở discovery | T-D1, T-D2, T-D3, Progressive Loading |
| `references/capability-assessment.md` — mục nhận diện công nghệ và trạng thái khảo sát | T-D3, T-D6, T-D7; bao phủ Đủ không bỏ khảo sát stack |
| `references/discovery-review.md` — hai trigger, scope initial/maintenance, compatibility, quyết định 5 nhánh, báo cáo | T-D4–T-D8; reporting requirements |
| `docs/architecture.md`, `maintenance.md`, `user-guide.md`, `knowledge/pss.md` | Đồng bộ hợp đồng và hướng dẫn |
| `docs/decisions.md` PSS-24; `docs/STATE.md` | Ghi quyền và tiến độ bảo trì |
| `tests/test_management_skill.py` + `tests/fixtures/t3-technology-discovery.md` | Contract regression và kịch bản T3 |

Không thêm reference mới: Progressive Loading vẫn còn đủ với hai tệp hiện có.

## 3. Bằng chứng kiểm thử

**Môi trường:** macOS 27.2.0 arm64, Python 3.x trong checkout, Skills CLI `skills@1.10.0` qua `npx` cho smoke.

**Tự động:** `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` → **11/11 PASS** (10 bài baseline v1.0.1 + 1 contract Technology-driven). `git diff --check` đạt. 5 liên kết nội bộ trong gói Skill hợp lệ.

**Hash ứng viên Skill (SHA-256):**

| Tệp | SHA-256 |
| --- | --- |
| `SKILL.md` | `405c86231ec68cd595e62718a520d4b04253776a666e672d00fec6bfa17af4f5` |
| `references/capability-assessment.md` | `548f23ccd725cb249bcb8cd65c3248718803a2d971970500472059934adcd5f8` |
| `references/discovery-review.md` | `fe3c5ab585fe1158265ccaee8e3bf7951863b1bdd27e379756b32b67833b0e7e` |

**Walkthrough fixture T3** ([t3-technology-discovery.md](../../tests/fixtures/t3-technology-discovery.md)): áp dụng entry point + references lên dữ kiện từng ca.

| Ca | Kết quả |
| --- | --- |
| 01 · Nhiều công nghệ, chưa có Skills | Nhận diện Next.js/React/Go; mở Technology-driven discovery; không bắt buộc cài mọi dependency; dừng ở đề xuất/giới hạn tra cứu. **PASS** |
| 02 · Rules/Knowledge đủ, còn giá trị bổ sung | Vẫn khảo sát; `Install` có điều kiện phê duyệt cho ứng viên official có quy trình mới. **PASS** |
| 03 · Skills đủ, ứng viên trùng | `Keep Existing` / `Reject` vì trùng; không cài thêm. **PASS** |
| 04 · Lệch major version | `Reject` theo compatibility. **PASS** |
| 05 · Fixture/template | `Reject`/`Defer`; không cài. **PASS** |
| 06 · Rỗng hoặc lỗi tìm kiếm | Ghi chưa xác minh/`Defer`; không bịa ứng viên. **PASS** |
| 07 · Maintenance không khảo sát lặp | Ghi đã nhận diện nhưng chưa khảo sát lại với lý do bằng chứng trước. **PASS** |
| 08 · Chưa phê duyệt | Câu hỏi phê duyệt; không ghi/cài. **PASS** |
| 09 · Baseline suite | 11/11 unittest PASS. **PASS** |

## 4. Rủi ro, giới hạn và backward compatibility

- **Hành vi so với v1.0.1:** ca “bao phủ đủ” có thể mở `discovery-review.md` khi còn Technology-driven survey — thay đổi có chủ đích, tương thích mở rộng (MINOR/`v1.0.2` candidate). Progressive Loading vẫn: không đọc discovery trước capability-assessment; không quét đệ quy cả cây Skill.
- **Global Skill chưa cập nhật:** production global vẫn là hành vi v1.0.1 cho đến khi có phê duyệt phân phối riêng.
- **Không có persistent survey state:** bằng chứng “đã khảo sát” phụ thuộc báo cáo/phiên/tài liệu project; có thể khảo sát lại nếu thiếu bằng chứng.
- **Walkthrough ≠ runtime agent:** T4 cần xác minh selection/loading/báo cáo trên agent thật và snapshot không ghi khi chưa duyệt.
- Kế thừa L1–L9 và G23-CRED/G23-GHCACHE deferred theo Maintenance Policy.

## 5. Đề xuất phạm vi T4 Runtime Verification

1. Chạy các ca 01–08 trên ít nhất một agent trong phạm vi duyệt (ưu tiên Codex; bổ sung Cursor/Kiro/Antigravity nếu được cấp). Mỗi ca một yêu cầu quản lý; ghi agent, phiên bản, model, cách nạp Skill và dấu vết đọc/tool đã lọc.
2. Xác nhận Technology-driven mở discovery khi stack cần khảo sát dù Gap-driven đủ; xác nhận ca 07 không tìm kiếm lặp; ca 08 snapshot trước/sau khớp.
3. Xác nhận không cài/ghi khi chưa có phê duyệt tường minh theo đích.
4. Chạy lại unittest trên SHA ứng viên; đối chiếu hash ba tệp Skill; trình review trước release authorization `v1.0.2` và trước cập nhật Global.

## 6. Kết luận

T3 Implementation đạt đủ deliverables tài liệu/hướng dẫn/regression tĩnh để review. Kết luận: **CONDITIONAL GO** — sẵn sàng T4 sau khi người dùng chấp nhận ứng viên; chưa đủ để phát hành hoặc phân phối Global.

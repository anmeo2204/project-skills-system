# Báo cáo đóng phát hành PSS Core v1.0.1

**Ngày:** 2026-12-05 (Asia/Ho_Chi_Minh)  
**Quyết định:** Chấp nhận R2.3 **CONDITIONAL GO**; ủy quyền phát hành `v1.0.1` ([PSS-23](../decisions.md#pss-23--release-authorization-v101)).  
**Trạng thái sau closure:** **Maintenance Mode**

---

## 1. Preflight

| Hạng mục | Kết quả |
| --- | --- |
| Nhánh | `main` sạch, khớp `origin/main` tại baseline nghiệm thu `f480cefe077779b837996d4a14c667e7343af305` trước commit tài liệu |
| Ứng viên Skill | `7363e23104e549bf974fea9cd5e779a92682761a` — cây `.agents/skills/manage-project-skills/` **khớp byte** với HEAD trước và sau tài liệu phát hành |
| Báo cáo R1–R2.3 | Đã đối chiếu; không mở remediation mới |
| Hồi quy | **10/10 PASS** — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` |
| Quét dữ liệu nhạy cảm | Không khớp mẫu token/private key/GitHub PAT trong cây làm việc (loại trừ `.git`) |
| Ràng buộc | Không đổi kiến trúc · không sửa thêm Management Skill · không cập nhật Global production · không đụng PSS Manager · không force-push |

---

## 2. Xác minh phát hành

*(Điền sau khi tag/publish — các giá trị bên dưới được xác minh trong cùng lượt closure.)*

| Hạng mục | Giá trị |
| --- | --- |
| Phiên bản | `v1.0.1` |
| Commit bất biến (peeled tag) | `04f252cb1ec5cb608ed97727de6ff2779c63c168` |
| Đối tượng annotated tag | `8253430637c693ee494c7eafcfcc023e9dde64ab` |
| GitHub Release | https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.1 |
| Source archive | `https://github.com/anmeo2204/project-skills-system/archive/refs/tags/v1.0.1.tar.gz` |
| SHA-256 archive | `dede719a5670435af1be0c85a076e86460ff83e842709a045b76f3ae13014a71` |
| Skill trong archive khớp ứng viên `7363e23` | **PASS** (3/3 tệp) |
| Hồi quy từ archive | **10/10 PASS** |
| Smoke `workspace.py` từ archive | **PASS** — `initialize` + `inspect` tạo đủ `AGENTS.md` và `.agents/{skills,rules,knowledge}` |
| Global production Skill | **Không đổi** (vẫn hash `v1.0.0`) |

---

## 3. Nội dung Management Skill đã phát hành

Ba tệp (không thay đổi so với ứng viên `7363e23`):

| Đường dẫn tương đối | SHA-256 |
| --- | --- |
| `SKILL.md` | `ec2259018ee26c8f73d1d47dbf6acd0b23eb0659e060dc4f62b56063c06296c9` |
| `references/capability-assessment.md` | `48436ab7a4a6c7ba1f60a308e9b37b092a665550675560f821452637844b586a` |
| `references/discovery-review.md` | `11e80c5a614187014efa128e02e3823572df60bc69f68877a686b0744a92fba9` |

### Khả năng đã tài liệu hóa trong bản phát hành

- Comprehensive Capability Assessment
- Gap-driven Recommendations
- Executable capability versus procedural guidance
- Canonical Source Protection (`.agents/skills/` là nguồn chuẩn)
- Explicit Approval Gate
- Progressive Loading
- Runtime acceptance: Codex, Cursor, Kiro, Antigravity (theo R2.2/R2.3)
- Giới hạn native discovery còn lại (không tuyên bố full native discovery)

---

## 4. Giới hạn và rủi ro được giữ nguyên

- **L1–L9** đã chấp nhận từ `v1.0.0`.
- **R2.3:** discovery catalog native của Kiro qua Paseo production chưa xác minh; Antigravity qua Paseo có thể cần permit tool chỉ đọc và dọn brain artifact.
- **G23-CRED**, **G23-GHCACHE:** OPEN / DEFERRED SECURITY RISKS — không chặn phát hành, chưa khắc phục.

---

## 5. Handoff Paseo PSS Manager

**Lưu ý:** Lượt này **không** sửa Paseo PSS Manager và **không** cập nhật Global Skill production. Dữ liệu dưới đây dành cho lượt pin/migration sau.

### Phiên bản và nguồn

| Trường | Giá trị |
| --- | --- |
| Release version | `v1.0.1` |
| Immutable commit SHA (ứng viên Skill) | `7363e23104e549bf974fea9cd5e779a92682761a` |
| Runtime acceptance commit | `f480cefe077779b837996d4a14c667e7343af305` |
| Tag | `v1.0.1` |
| Tag object SHA | `8253430637c693ee494c7eafcfcc023e9dde64ab` |
| Peeled commit SHA (tag^{}) | `04f252cb1ec5cb608ed97727de6ff2779c63c168` |
| Repo | `https://github.com/anmeo2204/project-skills-system.git` |
| Tag URL | `https://github.com/anmeo2204/project-skills-system/releases/tag/v1.0.1` |
| Archive URL | `https://github.com/anmeo2204/project-skills-system/archive/refs/tags/v1.0.1.tar.gz` |
| Skill path trong repo | `.agents/skills/manage-project-skills/` |
| Global target path | `~/.agents/skills/manage-project-skills/` |

### Inventory + SHA-256 — v1.0.1 (mục tiêu pin mới)

| relativePath | sha256 |
| --- | --- |
| `SKILL.md` | `ec2259018ee26c8f73d1d47dbf6acd0b23eb0659e060dc4f62b56063c06296c9` |
| `references/capability-assessment.md` | `48436ab7a4a6c7ba1f60a308e9b37b092a665550675560f821452637844b586a` |
| `references/discovery-review.md` | `11e80c5a614187014efa128e02e3823572df60bc69f68877a686b0744a92fba9` |

### Inventory + SHA-256 — v1.0.0 (known revision để Update an toàn)

| relativePath | sha256 |
| --- | --- |
| `SKILL.md` | `dcdd0f40c1ba22c5f2730d4a2063552b727e71a35c98cb3d033270b1badf7f30` |
| `references/discovery-review.md` | `8bcdfaa0163b90e6d764e812683727aeb1173de85048a6b855af6c4490dffc15` |

Peeled commit `v1.0.0`: `b5b0c7013783a7528e2e1749dad4317da9c68e59`  
Tag object `v1.0.0`: `fd14a741873a23699f0b8ba85019424ff03fe790`

### Cân nhắc migration Global Update

1. Pin mục tiêu phải chuyển từ **2 tệp** (`v1.0.0`) sang **3 tệp** (`v1.0.1`), gồm `references/capability-assessment.md`.
2. Bảng known-revision phải giữ exact hash `v1.0.0` (và pilot nếu vẫn hỗ trợ) để Update chỉ đồng bộ từ revision đã biết.
3. Cài mới / Update phải materialize đủ 3 tệp từ commit/tag `v1.0.1` (hoặc ứng viên `7363e23` — cùng nội dung Skill).
4. Bản Global đang ở `v1.0.0` (2 tệp) là **updateEligible** sau khi Manager nhận pin mới — không phải local/custom nếu hash khớp bảng `v1.0.0`.
5. **Không** cập nhật Global production trong lượt PSS Core này; cần phê duyệt riêng (tương tự A4).

---

## 6. Kết luận

PSS Core `v1.0.1` đã được ủy quyền, chuẩn bị tài liệu, phát hành và đóng theo Maintenance Mode. Không mở milestone remediation mới trừ khi có lỗi chặn phát hành mới được chứng minh.

Dừng sau closure này.

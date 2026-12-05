# PSS v1.0.1

Project Skills System (PSS) là AI Workspace dùng chung cho Codex, Cursor, Kiro và Antigravity. Tài nguyên của project nằm tại `.agents/` (Skills, Rules, Knowledge) và `AGENTS.md` là điểm vào. Mỗi agent dùng cơ chế native đã được xác minh. PSS không dùng adapter, wrapper hay bản sao theo provider.

Giấy phép: [MIT](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/LICENSE). Tài liệu và skill của bên thứ ba giữ thông báo bản quyền riêng.

## Có gì trong bản này

Bản vá Maintenance Mode sau `v1.0.0`. Không đổi kiến trúc workspace, Rules/Knowledge hay công cụ lifecycle.

- Management Skill `manage-project-skills` được cải thiện theo R1–R2.3:
  - **Comprehensive Capability Assessment** — khung đánh giá năng lực theo workflow project ([capability-assessment.md](.agents/skills/manage-project-skills/references/capability-assessment.md)).
  - **Gap-driven Recommendations** — chỉ đề xuất Skill khi khoảng trống có bằng chứng và quy trình lặp lại được.
  - **Executable capability versus procedural guidance** — phân biệt thiếu phép kiểm chạy được với thiếu hướng dẫn; ưu tiên dựng kiểm chứng trước khi thêm Skill ngoài.
  - **Canonical Source Protection** — giữ `.agents/skills/` là nguồn chuẩn; mirror theo provider cần bằng chứng runtime và phê duyệt riêng.
  - **Explicit Approval Gate** — mỗi thao tác ghi cần câu hỏi phê duyệt tường minh (động từ + đường dẫn đích).
  - **Progressive Loading** — đọc `capability-assessment.md` trước; chỉ mở `discovery-review.md` sau khi xác nhận khoảng trống Skill ngoài; không quét đệ quy cả cây Skill.
- Runtime acceptance trên Codex, Cursor, Kiro và Antigravity (R2.2 + R2.3 qua Paseo 0.18.1 khi cần).
- Giữ L1–L9 và rủi ro bảo mật deferred theo [PSS-19](docs/decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred).

## Native discovery — tuyên bố phạm vi

**Không** tuyên bố full native discovery catalog trên mọi provider.

| Provider | Khả năng đánh giá theo Skill | Native catalog discovery |
| --- | --- | --- |
| Codex | PASS (R2.2) | Đã xác minh trong phạm vi M4/UAT trước đó |
| Cursor | PASS (R2.2) | Đã xác minh project `.agents/skills/` |
| Kiro (native CLI/ACP V3) | Đã xác minh trước R2 | Discovery qua Paseo production vẫn **L1** (hạn chế) |
| Kiro qua Paseo 0.18.1 | PASS chức năng (R2.3) qua path/tool loading | Native catalog `.agents` qua Paseo **không** xác minh trong R2.3 |
| Antigravity qua Paseo | PASS chức năng (R2.3); cần permit tool chỉ đọc | Catalog protocol độc lập vẫn hạn chế (Qualified PASS lịch sử) |

## Bắt đầu

1. Clone PSS tại tag `v1.0.1`.
2. Chạy `python3 tools/workspace.py initialize /path/to/project`, rồi `inspect`.
3. Mở agent tại Git root của project. Cài Management Skill cấp project là tùy chọn.

Chi tiết: [Hướng dẫn sử dụng](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/user-guide.md) · [Provider setup](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/provider-setup.md).

## Nâng cấp từ v1.0.0

1. Sao lưu `AGENTS.md`, `.agents/` và lockfile nếu có.
2. So diff Management Skill: `v1.0.0` có **2** tệp; `v1.0.1` có **3** tệp (thêm `references/capability-assessment.md`).
3. Cập nhật project-scope hoặc Global Skill chỉ sau phê duyệt riêng. Phân phối Global **không** nằm trong bản phát hành này.
4. Chạy `inspect` và regression trước khi áp dụng rộng.

Xem [Skill lifecycle](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/skill-lifecycle.md) · [Maintenance](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/maintenance.md).

## Kết quả nghiệm thu

- Ứng viên nội dung Skill: `7363e23104e549bf974fea9cd5e779a92682761a`
- Runtime acceptance cuối: `f480cefe077779b837996d4a14c667e7343af305` (R2.3 **CONDITIONAL GO**)
- Hồi quy tự động: **10/10 PASS**
- Báo cáo: [R1](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/reports/R1-management-skill-improvement.md) · [R2.1](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/reports/R2.1-targeted-remediation.md) · [R2.2](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/reports/R2.2-cross-agent-acceptance.md) · [R2.3](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/reports/R2.3-paseo-native-runtime-acceptance.md) · [Closure](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/reports/R-release-v1.0.1-closure.md)

## Giới hạn đã được chấp nhận

Giữ L1–L9 từ `v1.0.0`, cộng điều kiện R2.3:

- Discovery catalog native của Kiro qua Paseo production chưa xác minh; nghiệm thu dựa trên loading path/tool và kết quả đánh giá.
- Antigravity qua Paseo có thể cần cấp quyền `run_command` chỉ đọc và dọn artifact brain mode `plan` ngoài fixture.

## Rủi ro bảo mật còn mở (deferred, chưa khắc phục)

- **G23-CRED** và **G23-GHCACHE** — OPEN / DEFERRED theo [PSS-19](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred). Không chặn phát hành. Không tuyên bố đã xử lý.

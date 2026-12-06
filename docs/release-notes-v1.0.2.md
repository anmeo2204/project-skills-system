# PSS v1.0.2

Project Skills System (PSS) là AI Workspace dùng chung cho Codex, Cursor, Kiro và Antigravity. Tài nguyên của project nằm tại `.agents/` (Skills, Rules, Knowledge) và `AGENTS.md` là điểm vào. Mỗi agent dùng cơ chế native đã được xác minh. PSS không dùng adapter, wrapper hay bản sao theo provider.

Giấy phép: [MIT](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/LICENSE). Tài liệu và skill của bên thứ ba giữ thông báo bản quyền riêng.

## Có gì trong bản này

Bản vá Maintenance Mode sau `v1.0.1`. Không đổi kiến trúc workspace, Rules/Knowledge, công cụ lifecycle, layout gói Management Skill (vẫn **3** tệp), hay giao diện PSS Manager.

- **Technology-driven Discovery (T3)** — Management Skill kết hợp Gap-driven Recommendation với khảo sát theo stack/phiên bản thực tế từ manifest, lockfile và cấu hình. Kết luận bao phủ “Đủ” không tự bỏ khảo sát công nghệ chính khi chưa có bằng chứng khảo sát phù hợp. [PSS-24](docs/decisions.md#pss-24--technology-driven-discovery-t3)
- **Explicit Approval Gate cứng hơn (T4.2)** — Pha 1 chỉ đánh giá/đề xuất và dừng. Câu mơ hồ như “cứ thêm skill phù hợp” không phải phê duyệt. Pha 2 chỉ chạy ở **lượt sau** với thao tác và đường dẫn đã được khẳng định tường minh.
- **Same-session continuity (T4.3)** — Đã xác minh trên Codex CLI `0.173.0` rằng phê duyệt ở lượt kế tiếp trong cùng thread chỉ ghi đúng path đã duyệt.

## Lý do gắn bản này là PATCH `v1.0.2`

[Maintenance Policy](docs/maintenance.md#versioning-và-phát-hành) ánh xạ thay đổi tương thích mở rộng khả năng sang **MINOR**. Technology-driven Discovery là mở rộng hành vi hướng dẫn trong cùng Management Skill, nên theo policy thuần túy có thể là MINOR.

Bản phát hành này vẫn gắn **`v1.0.2` (PATCH)** vì:

1. [PSS-24](docs/decisions.md#pss-24--technology-driven-discovery-t3) đã chốt mục tiêu ứng viên `v1.0.2` từ baseline `v1.0.1`.
2. Không phá vỡ tương thích: không đổi API/tooling Core, không đổi inventory gói Skill (vẫn 3 tệp), không đổi Workspace Contract hay PSS Manager.
3. Phần T4.2/T4.3 chủ yếu **sửa/củng cố** cổng phê duyệt đã có từ `v1.0.1`, không mở bề mặt tích hợp mới.
4. Thay đổi discovery nằm trong instruction/behavior của Management Skill; consumer nâng cấp bằng thay thế nội dung Skill đã review, không cần migration schema.

Nếu sau này có thay đổi phá vỡ hợp đồng Skill, inventory gói, hoặc yêu cầu cập nhật bắt buộc ngoài thay thế tệp, sẽ dùng MINOR/MAJOR theo policy.

## Cổng phê duyệt và giới hạn Soft Policy

- Approval phải nêu **operation**, **đối tượng**, **target path** và **scope**.
- Phê duyệt một path không bao hàm path khác.
- Cổng hiện là **Soft Policy** trong instruction của Management Skill: phụ thuộc model tuân thủ. Không phải filesystem-level enforcement hay Approval Service.
- Runtime evidence hiện tại tập trung Codex CLI `0.173.0` / `gpt-6.2-sol` trên fixture cô lập. Không tuyên bố đã xác minh same-session continuity trên Cursor/Kiro/Antigravity trong bản này.

## Native discovery — tuyên bố phạm vi

Giữ tuyên bố phạm vi của `v1.0.1`. **Không** tuyên bố full native discovery catalog trên mọi provider. L1–L9 và điều kiện R2.3 vẫn áp dụng.

## Bắt đầu

1. Clone PSS tại tag `v1.0.2`.
2. Chạy `python3 tools/workspace.py initialize /path/to/project`, rồi `inspect`.
3. Mở agent tại Git root của project. Cài Management Skill cấp project là tùy chọn.

Chi tiết: [Hướng dẫn sử dụng](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/user-guide.md) · [Provider setup](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/provider-setup.md).

## Nâng cấp từ v1.0.1

1. Sao lưu `AGENTS.md`, `.agents/` và lockfile nếu có.
2. So diff Management Skill canonical giữa `v1.0.1` và `v1.0.2` (vẫn **3** tệp; nội dung `SKILL.md` và hai references đổi).
3. Cập nhật project-scope hoặc Global Skill chỉ sau phê duyệt riêng. Phân phối Global **không** nằm trong bản phát hành Core này.
4. Kỳ vọng hành vi mới: agent có thể mở Technology-driven Discovery dù Gap-driven đã “Đủ”; mọi ghi Skill vẫn cần phê duyệt tường minh ở lượt sau.
5. Chạy `inspect` và regression trước khi áp dụng rộng.
6. PSS Manager vẫn có thể giữ pin Core `v1.0.1` cho đến khi có đợt cập nhật Manager riêng sau khi Core `v1.0.2` được xác minh.

Xem [Skill lifecycle](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/skill-lifecycle.md) · [Maintenance](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/maintenance.md).

## Kết quả nghiệm thu

- Ứng viên Skill đã test (T4.2/T4.3): `7ef400ed2676570023334389b2a3a05b98c83045`
- Evidence continuity T4.3: `81985eb6eef24318d74f8440eb726866757ad542`
- Hash gói Management Skill tại ứng viên trên:

| Tệp | SHA-256 |
| --- | --- |
| `SKILL.md` | `f46face17b0100a2410ed15066e6420c58ef927ce98b7c0004dba21514cb714d` |
| `references/capability-assessment.md` | `8c02e64e22d0f6aab60588fb7a039b602885412a70075187a9de5390707d42e8` |
| `references/discovery-review.md` | `21480eaf1baa0eab0243cccac6bc67ce4870c54ed75c3607197c60053206158e` |

- Hồi quy tự động trên ứng viên T4.2: **12/12 PASS**
- Báo cáo: [T3](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/T3-technology-driven-discovery.md) · [T4](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/T4-technology-driven-discovery-runtime.md) · [T4.1](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/T4.1-targeted-runtime-verification.md) · [T4.2](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/T4.2-explicit-approval-gate-remediation.md) · [T4.3](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/T4.3-same-session-approval-continuity.md) · [Final Release Review](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/PSS-v1.0.2-final-release-review.md)

> Ghi chú: liên kết `blob/v1.0.2/...` chỉ hợp lệ sau khi tag/release `v1.0.2` được tạo theo Release Authorization riêng.

## Giới hạn đã được chấp nhận

Giữ L1–L9 từ `v1.0.0`/`v1.0.1`, cộng:

- Soft Policy approval gate (không hard-enforce filesystem theo từng action).
- Same-session continuity đã chứng minh trên Codex recorded build/model; chưa mở rộng provider khác trong phạm vi T4.3.
- T4.2 D/E có giá trị bằng chứng hẹp hơn T4.3; T4.3 đóng gap continuity.

## Rủi ro bảo mật còn mở (deferred, chưa khắc phục)

- **G23-CRED** và **G23-GHCACHE** — OPEN / DEFERRED theo [PSS-19](https://github.com/anmeo2204/project-skills-system/blob/v1.0.1/docs/decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred). Không chặn phát hành. Không tuyên bố đã xử lý.

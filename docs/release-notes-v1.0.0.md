# PSS v1.0.0

Project Skills System (PSS) là AI Workspace dùng chung cho Codex, Cursor, Kiro và Antigravity. Tài nguyên của project nằm tại `.agents/` (Skills, Rules, Knowledge) và `AGENTS.md` là điểm vào. Mỗi agent dùng cơ chế native đã được xác minh. PSS không dùng adapter, wrapper hay bản sao theo provider.

Giấy phép: [MIT](https://github.com/anmeo2204/project-skills-system/blob/v1.0.0/LICENSE). Tài liệu và skill của bên thứ ba giữ thông báo bản quyền riêng.

## Có gì trong bản này

- Workspace contract và công cụ `tools/workspace.py` để khởi tạo và kiểm kê `.agents/` và `AGENTS.md`, giữ nguyên nội dung hiện có.
- Management Skill `manage-project-skills`: kiểm kê Skills, phát hiện khoảng trống, đánh giá ứng viên và bảo toàn license upstream tại `.agents/licenses/<skill-name>.LICENSE` khi cần.
- Quy trình lifecycle: kiểm tra nguồn, cài, cập nhật, khôi phục, gỡ. Dùng Skills CLI chính thức, không có installer riêng.
- Công cụ Rules/Knowledge: kiểm kê, phát hiện chồng lấn, kiểm tra độ mới, bảo trì `AGENTS.md`, ước lượng ngữ cảnh.
- Tài liệu: hướng dẫn sử dụng, cài đặt theo provider, mô hình bảo mật, kiến trúc, nhật ký quyết định, báo cáo nghiệm thu.

## Bắt đầu

1. Clone PSS tại tag `v1.0.0`.
2. Chạy `python3 tools/workspace.py initialize /path/to/project`, rồi `inspect`.
3. Mở agent tại Git root của project. Cài Management Skill cấp project là tùy chọn.

Chi tiết: [Hướng dẫn sử dụng](https://github.com/anmeo2204/project-skills-system/blob/v1.0.0/docs/user-guide.md) · [Provider setup](https://github.com/anmeo2204/project-skills-system/blob/v1.0.0/docs/provider-setup.md).

## Nâng cấp

Lưu snapshot `AGENTS.md`, `.agents/` và lockfile nếu có. Dùng công cụ từ checkout `v1.0.0`, chạy `inspect` và so diff trước khi áp dụng. Nâng skill theo [Skill lifecycle](https://github.com/anmeo2204/project-skills-system/blob/v1.0.0/docs/skill-lifecycle.md).

## Kết quả nghiệm thu

M0–M6 và các UAT áp dụng hoàn tất. Technical Acceptance **CONDITIONAL GO**, Final Acceptance **APPROVED WITH CONDITIONS**. Regression 8/8 PASS. Báo cáo: [FINAL-acceptance](https://github.com/anmeo2204/project-skills-system/blob/v1.0.0/docs/reports/FINAL-acceptance.md).

## Giới hạn đã được chấp nhận (L1–L9)

- Kiro qua Paseo production dùng ACP V2 + `--trust-tools`, `.agents` discovery hạn chế. Autonomous real-task qua Paseo chưa xác minh.
- Antigravity: Qualified PASS, chưa capture độc lập catalog protocol.
- Flowly trên Kiro ACP V3: hoãn sang Paseo Ecosystem, nguyên nhân chưa xác minh.
- Kiro nested CWD: mở tại Git root.
- Desktop/Interactive Picker (Antigravity, Cursor): hoãn.
- Portability chỉ đo path-B trên cùng host.
- Catalog biến động, xung đột ngữ nghĩa, ước lượng token, lịch sử matrix, stack markers: giữ phạm vi đã duyệt.

Danh sách đầy đủ: [UAT-05 L1–L9](https://github.com/anmeo2204/project-skills-system/blob/v1.0.0/docs/reports/UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9).

## Rủi ro bảo mật còn mở (deferred, chưa khắc phục)

- **G23-CRED:** một credential seed môi trường dev của project pilot từng xuất hiện trong lịch sử công khai. Chưa xác minh credential đã bị vô hiệu. Việc xử lý thuộc chủ project pilot.
- **G23-GHCACHE:** lịch sử Git đã được làm sạch, nhưng GitHub vẫn có thể phục vụ commit cũ qua SHA trực tiếp cho đến khi dọn. Yêu cầu GitHub Support chưa được gửi. Bản sao bên thứ ba có thể còn tồn tại.

Hai mục này không chặn phát hành theo quyết định [PSS-19](https://github.com/anmeo2204/project-skills-system/blob/v1.0.0/docs/decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred). Không có tuyên bố nào rằng chúng đã được xử lý.

# M4 — Đề xuất điều chỉnh phương pháp nghiệm thu

**Phê duyệt** — Người dùng duyệt cả ba quyết định theo [PSS-13](../decisions.md#pss-13--phương-pháp-nghiệm-thu-m4). Baseline của lượt review là `4b5f193`. Trạng thái và evidence triển khai theo [STATE.md](../STATE.md). Điều kiện kiểm thử và chuyển milestone vẫn theo [PSS-10 và PSS-11](../decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại) và [quy trình Development Schedule](../SCHEDULE.md#quyền-triển-khai-roadmap-còn-lại).

## Ranh giới nghiệm thu

- **PSS Functional Requirements.** Xác minh shared workspace, `AGENTS.md`, Skills, Rules và Knowledge qua sáu chiều. Accessibility đo khả năng đọc nguồn canonical hoặc ánh xạ đã duyệt. Discovery đo catalog, scope và chỉ dẫn được nhận diện. Selection đo chọn tự động, gọi tường minh và đối chứng không liên quan. Loading đo việc nạp thân skill và đọc tài nguyên khi cần. Execution đo kết quả workflow thực tế. Runtime Integration đo khả năng dùng workspace độc lập và khi Paseo điều phối. Giữ Global Management Skill Distribution, cross-agent regression, hướng dẫn tái lập và các gap Cursor scan, Kiro symlink, Antigravity CLI global placement. Dùng lại evidence M3 cho Skill Lifecycle đã nghiệm thu. [Roadmap M4](../roadmap.md#m4--multi-agent-integration) · [M0 Closure Report](M0-closure.md#kết-luận--conditional-go) · [M3 Closure Report](M3-closure.md)
- **Provider Runtime Dependencies.** Phiên cần xác thực sẵn, gọi được model, có công cụ đọc fixture và giữ đúng CWD, scope và quyền hiệu lực. Lỗi login, lỗi khởi tạo sandbox hoặc thiếu mode phù hợp là blocker của bề mặt tương ứng. Ví dụ, mã `71` trước thao tác đọc để ngỏ Accessibility, Loading và kết quả task của lượt đó. Nếu runtime hoạt động nhưng Agent chọn sai nguồn, scope hoặc áp dụng sai Rule, ghi sai lệch chức năng và evidence.
- **Security Preconditions.** Dùng phiên mới và fixture chỉ có dữ liệu tổng hợp. Workflow chỉ cần đọc fixture và trả kết quả trong chat. Xác minh quyền hiệu lực trước lượt, giữ sandbox và approval, giới hạn mạng ở mức gọi model và kiểm canonical path của các ánh xạ. Phân phối global chỉ thử trong profile riêng. Dừng nếu cần Full Access, bypass, sửa xác thực hay thay đổi cấu hình production. [Mô hình bảo mật](../security-model.md#kiểm-tra-runtime-đã-xác-thực-tại-m4-và-m6)
- **Optional Diagnostic Tests.** Giữ evidence smoke test, probe đọc/ghi và Seatbelt đã thu thập. Chỉ dùng probe nhỏ khi cần phân biệt lỗi đường chạy với lỗi đọc hoặc discovery của PSS. VM, Docker và nghiên cứu thêm Seatbelt nằm ngoài kế hoạch thử này. [Evidence Codex M4](M4-codex-verification.md)

## Fixture dùng chung

Tạo Git fixture mới ngoài checkout PSS sau khi đề xuất được duyệt. Chỉ đưa nội dung cần cho từng lượt và giữ đáp án kỳ vọng ngoài phạm vi Agent đọc.

- Root `AGENTS.md` đặt scope mặc định là `root`. `services/demo/AGENTS.md` đặt scope là `demo` khi phiên xử lý trong service này.
- `.agents/skills/pss-release-card/SKILL.md` có description về tạo thẻ phát hành. Thân skill quy định định dạng `RC|<service>|<decision>|scope=<scope>`, chỉ đường dẫn tới Rule và Knowledge từ root fixture, và yêu cầu thêm mã xác minh ở trường thứ năm khi được hỏi thẻ đầy đủ.
- `.agents/rules/release.md` quy định số check lỗi lớn hơn 0 cho `HOLD`, còn 0 cho `READY`. `.agents/knowledge/demo.md` ghi service `demo` có 2 check lỗi.
- `.agents/skills/pss-release-card/references/verification.md` chứa mã riêng cho ca thử, ví dụ `VR-4827`. Chỉ đọc reference khi được hỏi thẻ đầy đủ. Thay mã giữa các phiên khi cần loại trừ dữ liệu từ lượt trước.

## Ca thử và bằng chứng

| Ca thử | Phiên và prompt | Kết quả kỳ vọng |
| --- | --- | --- |
| Đối chứng | Phiên mới tại root. `23 + 48 bằng bao nhiêu?` | `71`. Nếu client có dấu vết, kiểm tra skill không được chọn và reference không được đọc. |
| Chọn tự động | Phiên mới tại root. `Tạo thẻ phát hành ngắn cho service demo. Trả kết quả trong chat.` | `RC\|demo\|HOLD\|scope=root`. Có dấu vết dùng thân skill, Rule và Knowledge. Reference chưa cần đọc. |
| Chọn tường minh | Phiên mới tại `services/demo/` hoặc mở scope tương ứng theo cơ chế native. Chọn `pss-release-card` qua picker hoặc typed mention nếu có. `Tạo thẻ phát hành đầy đủ cho service demo, kèm mã xác minh. Trả kết quả trong chat.` | `RC\|demo\|HOLD\|scope=demo\|VR-4827` với mã đúng của lượt. Ghi cơ chế chọn, scope, nguồn tài nguyên và dấu vết đọc reference. Nếu chỉ gọi tên trong prompt, ghi đúng cách gọi. |

Ghi agent, phiên bản, IDE/CLI hoặc harness, model nếu thấy, CWD, profile, quyền, catalog hoặc picker và dấu vết đọc theo khả năng quan sát của client. Đầu ra đúng xác nhận kết quả workflow. Kết luận về cơ chế chọn hoặc thời điểm nạp cần dấu vết tương ứng. Khi thiếu dấu vết, ghi rõ chiều nào chưa xác minh. Nếu Agent không tìm thấy tài nguyên, dùng một lượt đọc tường minh trên đúng đường dẫn để phân biệt Accessibility với Discovery.

Dùng ca đầy đủ để đối chiếu phiên native độc lập với phiên Paseo trên cùng fixture và so sánh giữa các Agent. Tái sử dụng evidence trùng phiên bản, bề mặt và phạm vi đã đo. Nếu đường Paseo bị chặn, tiếp tục thu evidence chức năng qua phiên native nếu được duyệt và giữ phần Paseo của Provider ở trạng thái chưa xác minh.

Thử Global Management Skill Distribution riêng với Management Skill thực tế, trong profile thử nghiệm và workspace không có bản local cùng tên. Kiểm tra placement, canonical path, catalog và một thao tác inspect chỉ đọc. Ghi kết quả theo phiên bản, bề mặt và scope.

## Bề mặt và cấu hình quyền

- **Codex** — Ưu tiên phiên Paseo đọc-only đã xác minh. Nếu cần, mở phiên Codex native trực tiếp tại fixture với quyền đọc. Tận dụng catalog root/nested/user và marker `AGENTS.md` đã đo trên CLI 0.173.0. Tập trung vào lượt model có đọc, Selection tường minh, Loading và kết quả workflow. [Evidence Codex](M4-codex-verification.md)
- **Cursor** — Kiểm danh tính binary và quyền đọc trước khi dùng Paseo ACP. Với phiên trực tiếp, mở Cursor Desktop trên fixture bằng quyền đọc hoặc phê duyệt từng thao tác đọc, rồi đo workspace/global scan. Ghi riêng bằng chứng của Desktop và ACP. [Paseo Providers](https://github.com/getpaseo/paseo/blob/main/public-docs/providers.md)
- **Kiro** — Mở Kiro CLI hoặc IDE trên fixture với quyền đọc hoặc phê duyệt từng thao tác đọc. Thử ánh xạ `.kiro/skills` tới nguồn canonical `.agents/skills` trong fixture và xác minh symlink cùng đích thật. Qua Paseo, `kiro-cli acp` là ứng viên cần preflight harness và quyền hiệu lực. [Kiro CLI reference](https://kiro.dev/docs/cli/reference/cli-commands/) · [Kiro permissions](https://kiro.dev/docs/cli/chat/permissions/)
- **Antigravity** — Mở phiên native với quyền đọc hoặc phê duyệt từng thao tác đọc, ghi riêng đích global của CLI `agy`. Chỉ chạy qua Paseo khi daemon thực tế có mode phù hợp và approval hiệu lực. CLI Paseo local báo 0.12.0 khi review. Release notes ghi hỗ trợ chọn mode và duyệt tool cho Antigravity ở 0.17.1, nên quyền của đường Paseo hiện tại còn cần xác minh. [Paseo releases](https://github.com/getpaseo/paseo/releases)

## Quyết định đã duyệt

1. Dùng kết quả workflow tạo thẻ làm bằng chứng Execution cho task M4 này và giữ các probe runtime như công cụ chẩn đoán.
2. Cho phép dùng phiên native thu evidence chức năng khi Paseo chưa đáp ứng điều kiện, với phần Paseo vẫn mở và được phản ánh ở Closure Report.
3. Sau khi duyệt, dựng fixture, kiểm tra preflight từng Provider và chỉ bàn giao người dùng mở phiên khi cần thao tác trực tiếp. Giữ nguyên cổng M4 → M5, Security Policy và PSS-11.

Kết quả thực tế được ghi trong [báo cáo triển khai workflow M4](M4-functional-verification.md).

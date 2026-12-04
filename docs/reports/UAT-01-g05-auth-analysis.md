# UAT-01 — G05 Cursor Authentication Blocker Analysis

Ngày 2026-12-04 (Asia/Ho_Chi_Minh) · Cursor Agent `2026.12.02-8b70b6c` · macOS Darwin 27.2.0  
Phạm vi: phân tích blocker đăng nhập isolated HOME. **Không** xóa/sửa/đọc/sao chép credential. **Không** logout production. **Không** đổi default Keychain hay global config.

[PSS-11](../decisions.md#pss-11--kiểm-thử-runtime-đã-xác-thực) · [Security model](../security-model.md) · [UAT-01 G05/G06](UAT-01-cursor-g05-g06.md)

## 1. Isolated HOME và macOS Keychain

**Kết luận:** Isolated `HOME` **không** tách credential Cursor CLI khỏi production trên macOS.

| Thành phần | Phạm vi theo HOME? | Ghi chú |
| --- | --- | --- |
| File config / skills dưới `~/.cursor/` | Có | `HOME=/tmp/...` đổi đường dẫn filesystem |
| Login token (mặc định macOS) | **Không** | Generic password Login Keychain: service `cursor-access-token` (và refresh), account `cursor-user` — định danh cố định, không gắn HOME |
| Production login | Dùng chung Keychain | Cùng service/account với mọi `HOME` |

Lỗi người dùng báo: *Cursor couldn't save your login to the macOS keychain (security exit code 154)* và gợi ý xóa item `cursor-access-token` / `cursor-user` khớp mô hình **ghi đè/xung đột item Keychain dùng chung**, không phải “HOME trống thiếu auth file”.

Do đó runbook G05 trước đây (login dưới isolated HOME với store mặc định) **không an toàn/không khả thi** trên macOS khi production đã có login Keychain — trừ khi đụng credential production (cấm trong lượt này).

## 2. Cơ chế auth Cursor CLI (nguồn công khai)

Tín hiệu chính thức / staff Cursor trên forum CLI (2026) và mô tả storage đã công bố:

| Store | Cách bật | Nơi lưu | Ghi chú |
| --- | --- | --- | --- |
| **Keychain** (mặc định macOS) | Mặc định | Login Keychain, service/account cố định | Dùng chung mọi HOME |
| **File** | `AGENT_CLI_CREDENTIAL_STORE=file` | `~/.cursor/auth.json` (theo HOME) | Staff khuyến nghị khi Keychain lỗi ghi; vẫn có thể thử đụng Keychain tùy phiên bản |
| **Memory + API key** | `CURSOR_API_KEY` + `AGENT_CLI_CREDENTIAL_STORE=memory` | Không ghi đĩa | Phù hợp CI; cần secret do người dùng cung cấp qua kênh chính thức |

CLI `login` / `status` không cung cấp tùy chọn “keychain riêng theo HOME”. Không nghiên cứu sâu runtime internals ngoài mức cần phân loại blocker.

Nguồn: [Cursor forum — keychain login](https://forum.cursor.com/t/errsecitemnotfound-couldnt-find-your-saved-login-in-the-macos-keychain/167325); docs skills path vẫn tách biệt với auth ([Agent Skills](https://cursor.com/docs/context/skills)).

## 3. Phương án xác minh G05 — đối chiếu Security Policy

PSS-11: dùng runtime đã đăng nhập qua cơ chế chính thức; **không** đọc/sao chép/sửa credential; **không** đổi trạng thái đăng nhập production; dừng nếu phương án đòi sửa authentication, đổi production hoặc hạ kiểm soát.

| Phương án | An toàn / đơn giản? | Kết quả đánh giá |
| --- | --- | --- |
| A. Login isolated HOME + Keychain mặc định | Không | Đã fail (exit 154); xung đột store dùng chung |
| B. Xóa Keychain item rồi login lại | **Cấm** | Đụng credential production; risk logout/hỏng login hiện tại |
| C. `AGENT_CLI_CREDENTIAL_STORE=file` + isolated HOME login | Không đủ chắc / không đơn giản | Có thể tránh ghi Keychain theo hướng dẫn staff, nhưng cần login mới, có thể vẫn chạm Keychain tùy bản CLI; chưa được phép thử nếu còn rủi ro production |
| D. `CURSOR_API_KEY` + memory | Ngoài phạm vi đơn giản | Cần secret người dùng; không phải phân phối skill user-dir thuần |
| E. Runtime production đã auth + ghi skill vào `~/.cursor/skills` | Đụng global env | Trái ràng buộc “không đổi global”; chỉ nếu người dùng phê duyệt thao tác tạm rồi gỡ |
| F. Runtime production đã auth + chỉ project skill | Không đủ G05 | Đó là project-scope (đã có G06/M4), không chứng minh user-global |

**Không có phương án vừa an toàn (theo ràng buộc hiện tại) vừa đơn giản vừa đủ chứng minh G05 user-global trên macOS trong điều kiện Keychain dùng chung.**

## 4. Phân loại G05

Ghi nhận **provider authentication / credential-isolation limitation** trên macOS:

- Official user skill path đã xác định (`~/.cursor/skills`, `~/.agents/skills`).
- Không thể dựng profile auth cô lập bằng chỉ đổi `HOME` khi store mặc định là Login Keychain toàn cục.
- Không thực hiện xóa Keychain, logout, hay ghi `~/.cursor/skills` production trong lượt này.

G05 giữ **REQUIRED BEFORE RELEASE · NOT VERIFIED** cho đến khi người dùng chọn một phương án nghiệm thu thay thế dưới đây (hoặc cung cấp điều kiện an toàn mới).

## 5. Phương án nghiệm thu thay thế — chờ phê duyệt

| Mã | Phương án | Hệ quả nếu duyệt |
| --- | --- | --- |
| **ALT-1** | Chấp nhận G05 là **ACCEPTED LIMITATION** cho v1.0.0: Cursor dùng Management Skill **project-scope** + `AGENTS.md`; user-global documented nhưng không bắt buộc PASS trên macOS khi auth không cô lập được bằng HOME | Release Gate có thể bỏ G05 khỏi blockers kỹ thuật; ghi limitation trong user guide |
| **ALT-2** | Người dùng **tự** thử `AGENT_CLI_CREDENTIAL_STORE=file` + isolated HOME login (không xóa Keychain). Nếu `status` OK và không đụng production, báo PSS chạy lại probe G05 | Chỉ mở lại G05 khi có tín hiệu login file-store thành công |
| **ALT-3** | Người dùng phê duyệt thao tác tạm: đặt probe skill vào production `~/.cursor/skills/<unique>/`, reuse auth hiện có, PSS đo catalog path rồi **người dùng gỡ** | Đổi global có kiểm soát; cần approval riêng từng bước |

Khuyến nghị audit: **ALT-1** nếu ưu tiên không đụng auth/global; **ALT-2** chỉ khi người dùng chấp nhận tự thử file-store.

## 6. UAT-01 còn lại

Giữ nguyên: G06 PASS, G10 deferred, distribution UX, G15/G16, regression. Không hạ tiêu chí khác để bù G05.

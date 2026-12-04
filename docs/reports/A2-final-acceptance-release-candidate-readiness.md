# A2 Final Acceptance & Release Candidate Readiness

2026-12-04 (Asia/Ho_Chi_Minh) · `anmeo2204/project-skills-system` · `main` · baseline `a53795428ea191981ebae7a5bb3ddfc53d3cbd2a`

> **Cập nhật PSS-19 (2026-12-04):** điều kiện G23-CRED và G23-GHCACHE bên dưới đã được thay bằng quyết định chuyển thành OPEN / DEFERRED SECURITY RISKS, không chặn phát hành. Dòng "không thấy `LICENSE`" ở bảng kiểm tra là trạng thái tại A2; PSS đã thêm MIT `LICENSE` ở PSS-18. Nội dung gốc giữ nguyên. [PSS-19](../decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred) · [release notes](../release-notes-v1.0.0.md)

**Kết luận** — Final Acceptance **APPROVED WITH CONDITIONS**. Hồ sơ Release Candidate đã chuẩn bị để review. A3 **AWAITING_APPROVAL** và `v1.0.0` chưa phát hành.

## Quyết định đã duyệt

- **A1 APPROVED**. Commit baseline của A1 được chấp nhận.
- **Technical Acceptance CONDITIONAL GO**. M0–M6 và các UAT áp dụng **COMPLETED**, L1–L9 **ACCEPTED**, G21 **CLOSED**. G23-HIST **RESOLVED** trong reachable Git history. UAT-05C ghi nhận 12/12 safety gates PASS và 0 blob nhạy cảm reachable.
- **Final Acceptance APPROVED WITH CONDITIONS**. Hai điều kiện bảo mật trước phát hành được ghi ở mục dưới.
- **Security Closure OPEN**. G23-CRED và G23-GHCACHE vẫn còn mở.
- **Release Authorization PENDING**. A3 cần phê duyệt riêng cho bản phát hành. [PSS-17](../decisions.md#pss-17--a2-final-acceptance) · [UAT-05C](UAT-05C-production-history-remediation.md#3-ma-trận-xác-minh)

## Thay đổi tài liệu

- [README](../../README.md) và [STATE](../STATE.md) cập nhật phê duyệt A1/A2, phạm vi hiện hành và điểm dừng A3.
- [Nhật ký quyết định](../decisions.md#pss-17--a2-final-acceptance) ghi phê duyệt tại PSS-17. [Final Acceptance](FINAL-acceptance.md#release-gates) và [Release Gap Register](release-gap-register.md) đồng bộ điều kiện và checklist.
- Báo cáo UAT, bảng bằng chứng, ánh xạ commit và quyết định lịch sử giữ nguyên theo baseline.

## Kiểm tra Release Candidate

| Kiểm tra | Kết quả |
| --- | --- |
| Baseline và remote | `HEAD`, local `origin/main` và remote `refs/heads/main` khớp baseline. Worktree sạch trước A2. |
| Version consistency | `v1.0.0` là phiên bản PSS dự kiến. Không có tag này ở local hay remote. Kiểm kê không thấy manifest phiên bản phát hành PSS. Manifest của các stack nằm trong test fixtures. Provider setup, quy trình lifecycle và smoke test dùng Skills CLI 1.10.0. |
| Regression hiện hành | **8/8 PASS** với `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` trên macOS, Python 3.15.2, Node 22.23.4 và npx 10.9.9. Gồm workspace 4/4, rules/knowledge 3/3 và Skills CLI add/remove 1/1 trong fixture cô lập. |
| Liên kết và bằng chứng | 154 liên kết và anchor nội bộ hợp lệ trong 11 tài liệu, gồm hướng dẫn cài đặt và nâng cấp. So sánh diff với baseline xác nhận bằng chứng UAT và mã nguồn nguyên trạng. |
| Cài đặt | Chuẩn bị checkout phiên bản đã duyệt, chạy `python3 tools/workspace.py initialize /path/to/project`, sau đó chạy `inspect`. Cài Management Skill cấp project là tùy chọn. [Hướng dẫn sử dụng](../user-guide.md#cài-nhanh-trên-project-mới) · [Provider setup](../provider-setup.md#bước-chung-cho-mọi-provider) |
| Nâng cấp | Lưu snapshot `AGENTS.md`, `.agents/` và lock nếu có. Kiểm kê workspace và local edits. Dùng bộ công cụ từ checkout phiên bản đã duyệt, chạy `inspect` và so diff. Khi nâng skill, review revision ghim, chạy thử trong fixture và áp dụng quy trình cập nhật đã duyệt theo từng đích. [Skill lifecycle](../skill-lifecycle.md#thao-tác) |
| License metadata | Kiểm kê không thấy `LICENSE` hoặc `COPYING` cấp repository. MIT trong bằng chứng pilot thuộc skill upstream. Nếu dự định công bố giấy phép phân phối cho chính PSS, người dùng cần quyết định riêng trước khi thêm tệp hoặc mô tả license cho PSS. |
| Checklist và release notes | Đã đối chiếu checklist với PSS-17 và soạn ghi chú phát hành bên dưới. Các bước A3 hiện ở trạng thái chờ. |

### Trạng thái khóa

A2 xác minh lại kết quả recovery của A1. ACP PID `87143` và helper PID `87145` đã thoát, session Antigravity `e930b8b` vẫn archived, daemon Paseo PID `2390` phản hồi bình thường. Kiểm tra tiến trình, file descriptor và lịch Paseo không phát hiện runtime thay thế hoặc lượt cũ đang ghi trong checkout. Khóa cũ đã được gỡ ở A1. A2 lấy khóa bằng `mkdir` nguyên tử tại Git common directory và giải phóng sau bước xác minh cuối. [Quy trình khóa](../SCHEDULE.md#đầu-lượt-và-quyền-ghi)

## Điều kiện phát hành còn mở

- [ ] **G23-CRED — Mandatory Release Gate.** Ghi nhận bằng chứng xác minh độc lập rằng credential đã lộ không còn hợp lệ. Bằng chứng đưa vào PSS chỉ gồm kết quả đã loại bỏ dữ liệu nhạy cảm.
- [ ] **G23-GHCACHE — OPEN.** Yêu cầu GitHub Support đã soạn và chưa gửi. Cần xác minh purge hoặc ghi quyết định riêng của người dùng chấp nhận rủi ro tồn dư. Nếu người dùng chấp nhận rủi ro, tình trạng purge vẫn được ghi là chưa xác minh.
- [ ] **Release Authorization — PENDING.** Người dùng cấp quyền riêng cho A3 khi hai điều kiện trên đã được đáp ứng. Commit/push các tài liệu A2 cũng cần phê duyệt riêng sau review.

## Giới hạn đã chấp nhận và cải tiến hoãn lại

- **L1–L4** — Kiro qua Paseo production có giới hạn discovery, autonomous real-task qua Paseo chưa xác minh, Antigravity có Qualified PASS với khoảng trống bằng chứng catalog, Flowly trên Kiro ACP V3 hoãn sang Paseo Ecosystem.
- **L5–L7** — Kiro nested CWD dùng Git root, các giao diện Desktop/Interactive Picker theo G09/G10 được hoãn, portability Path-B chỉ được đo trên cùng host.
- **L8–L9** — Biến động catalog, xung đột ngữ nghĩa, ước lượng token, lịch sử matrix và stack markers giữ phạm vi nghiệm thu đã duyệt. Các mục hoãn tiếp tục theo backlog. [Quyết định L1–L9](UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9) · [Compatibility Backlog](compatibility-backlog.md)

## Bản nháp release notes — PSS v1.0.0

- Workspace dùng chung cho Skills, Rules và Knowledge tại `.agents/`, với `AGENTS.md` làm điểm vào. Bộ công cụ hỗ trợ khởi tạo, kiểm kê, rà soát Rules/Knowledge và ước lượng ngữ cảnh.
- Management Skill hỗ trợ phát hiện và đánh giá khoảng trống Skills. Quy trình lifecycle bao gồm kiểm tra nguồn, cài đặt, cập nhật, gỡ và phục hồi trong phạm vi đã duyệt.
- Tài liệu cài đặt mô tả phạm vi đã xác minh cho từng provider. Khi dùng Kiro, mở ở Git root. Hỗ trợ Picker, portability trên hardware thứ hai và các giới hạn runtime được ghi trong báo cáo tương thích.
- Bắt đầu với [Hướng dẫn sử dụng](../user-guide.md) và [Provider setup](../provider-setup.md). Nâng skill theo [Skill lifecycle](../skill-lifecycle.md#thao-tác).

## Kế hoạch A3

1. Đối chiếu bằng chứng độc lập G23-CRED và kết quả purge hoặc quyết định riêng về G23-GHCACHE. Xác nhận Release Authorization riêng của người dùng và phạm vi tag/publish.
2. Xác nhận SHA ứng viên sau khi A2 được review, commit và push theo quyền riêng. Đối chiếu remote `main`, xác nhận worktree sạch, kiểm tra tag `v1.0.0` chưa tồn tại và chạy lại regression trên đúng SHA ứng viên.
3. Khi có quyền phát hành, tạo annotated tag `v1.0.0` trỏ đúng SHA đã duyệt và push riêng ref của tag. Đối chiếu peeled remote tag với SHA. Trong release notes, trỏ các liên kết tài liệu tới tag đã xác minh rồi publish GitHub Release bằng bản notes được duyệt.
4. Kiểm tra release công khai có đúng phiên bản, tag, SHA, notes và source archive. Smoke test khởi tạo và inspect workspace từ bản phát hành trong fixture cô lập. Ghi link release và kết quả vào state theo quyền đã cấp. Dừng và báo cáo khi có bất kỳ sai lệch nào.

# UAT-05C Production History Remediation

> Cập nhật PSS-19: Support cleanup và credential (mục 4, 6, 7) vẫn **OPEN / DEFERRED SECURITY RISKS**. Chúng không còn chặn phát hành và chưa được khắc phục. [PSS-19](../decisions.md#pss-19--final-release-decision-và-chuyển-security-risks-sang-deferred)

**Khuyến nghị Technical Acceptance** — **CONDITIONAL GO**. Targeted production history scrub đã hoàn tất. G23-HIST **RESOLVED** trong lịch sử Git reachable.

**Trạng thái phát hành** — Security Closure còn mở G23-CRED và G23-GHCACHE. Final Acceptance và Release Authorization riêng đều chờ duyệt. `v1.0.0` chưa phát hành. [Release gates](FINAL-acceptance.md#release-gates)

**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Quyền thực hiện** — Option B, force-with-lease tới `main` được cấp tường minh. Rollback, tag và publish không được cấp.

## 1. Kết quả

| Mục | Giá trị |
| --- | --- |
| HEAD gốc | `8a8b8b6bfcf9f39a3bd76704dfc9e90544a8e6ca` |
| HEAD sau rewrite | `1000244eb7d054c878517c10e9f5741875223158` |
| Tree (trước và sau) | `39255e45e0dfc0b10fce7270c8c25da3e7c63b70` |
| Lệnh push | `git push --force-with-lease=refs/heads/main:8a8b8b6… origin main:main` |
| Remote refs sau push | chỉ `refs/heads/main` → `1000244…` |

HEAD cuối của `main` sau khi thêm commit tài liệu này là SHA được báo trong bàn giao (push fast-forward thường trên `1000244`).

## 2. Phạm vi thay đổi

Chỉ hai đường dẫn dưới `docs/reports/evidence/g21-closure-antigravity/`:

- `phase2-review.assistant.txt`
- `phase2-review.logs.json`

Blob ở mọi revision được thay bằng nội dung đã sanitize có ở tip (khớp từng byte với bản đã kiểm chứng ở UAT-05B). Không xóa tệp. Không đổi đường dẫn khác, message, tác giả hay thời gian commit. Công cụ: `git-filter-repo` v2.47.0, script một tệp có SHA-256 `67447413e273fc76809289111748870b6f6072f08b17efe94863a92d810b7d94`, trùng byte với bản tải trực tiếp từ tag upstream `v2.47.0` tại thời điểm chạy.

## 3. Ma trận xác minh

| # | Gate | Kết quả | Bằng chứng |
| --- | --- | --- | --- |
| 1 | Không còn blob reachable chứa chi tiết finding | **PASS** | 3 → 0 blob khớp |
| 2 | Không còn blob reachable chứa giá trị mật khẩu seed dev | **PASS** | 2 → 0 blob, kiểm bằng so khớp giá trị chính xác |
| 3 | Tree hiện tại giống hệt baseline | **PASS** | cùng tree OID `39255e45…`, manifest 282 tệp trùng |
| 4 | Mã nguồn PSS không đổi | **PASS** | 0 thay đổi ở `tools/`, `tests/`, `.agents/` ở mọi commit |
| 5 | Nội dung lịch sử không liên quan được giữ | **PASS** | 32/34 commit có tree trùng hoàn toàn. Hai commit còn lại chỉ khác hai tệp ở mục 2 |
| 6 | Branch, tag, commit đầy đủ | **PASS** | 34 commit trước và sau, 1 branch, 0 tag, không commit nào bị bỏ |
| 7 | Regression | **PASS** | 8/8 OK |
| 8 | JSON/JSONL hợp lệ | **PASS** | 107/107 |
| 9 | `git fsck --full` | **PASS** | 0 dòng cảnh báo |
| 10 | Backup và ánh xạ commit | **PASS** | Bundle `git bundle verify` OK. Ánh xạ ở mục 5 |
| 11 | Remote HEAD không đổi trước push | **PASS** | Kiểm tra lúc tạo mirror và ngay trước khi push |
| 12 | Không mở rộng phạm vi | **PASS** | Metadata 34 commit giống hệt. Mẫu private cũng không có trong message |
| P | Sau push, clone mới | **PASS** | HEAD `1000244…`, cùng tree, 34 commit, 0 blob nhạy cảm, fsck sạch, 8/8 OK |

Nội dung mẫu nhận diện và giá trị mật khẩu được giữ trong `~/.pss-uat05b/` (ngoài repository), không đưa vào tài liệu.

## 4. Trạng thái theo từng bề mặt

Kiểm tra truy cập qua SHA, fork, PR, tag, release và wiki bên dưới được ghi tại thời điểm xác minh UAT-05C.

| Bề mặt | Trạng thái |
| --- | --- |
| Lịch sử Git reachable trên `origin/main` | **REMEDIATED** (mục 3) |
| Cache và object không còn ref trên GitHub | **CHƯA XỬ LÝ.** GitHub vẫn trả commit cũ qua SHA trực tiếp sau push. Kiểm tra bằng API: `5c1105c…` và `8a8b8b6…` vẫn truy cập được. Cần Support (mục 6) |
| Bản sao bên thứ ba, clone, bản lưu web | **KHÔNG THỂ ĐẢM BẢO.** Coi dữ liệu đã từng công khai là đã lộ |
| Backup local chưa sanitize | **GIỮ** có kiểm soát (mục 8) |
| Fork, PR, tag, release | 0 / 0 / 0 / 0. Không có ref phụ |
| Wiki | Bật nhưng repo wiki không tồn tại khi truy cập có xác thực. Không có nội dung để lộ |
| Credential seed dev của pilot | **CHƯA XỬ LÝ** (mục 7). Rewrite không vô hiệu hóa giá trị đã lộ |

Không tuyên bố đã xóa dữ liệu khỏi GitHub hay bản sao bên thứ ba.

## 5. Ánh xạ commit

Chỉ bốn commit đổi hash. Ba commit đầu chứa hoặc nằm sau blob bị thay. 30 commit còn lại không đổi hash.

| Gốc | Mới | Ghi chú |
| --- | --- | --- |
| `5c1105c1846e284659e8870386b96c3f9d1b0166` | `bae85e80e8b894328c3a5d33fcae09d65a791fdd` | Thay 2 blob |
| `2daccde0fbe76d456fc4bbf440989dd3c25eff98` | `4033da5a472ee580a083c607cd0b0d8a4ea8284a` | Thay 2 blob. Baseline của UAT-05 |
| `1fdc274a4c7347b2001f8f49fc33733bd404eed4` | `f427cc6df90193235e44450f50d27c49809a1e54` | Tree không đổi. Commit UAT-05 |
| `8a8b8b6bfcf9f39a3bd76704dfc9e90544a8e6ca` | `1000244eb7d054c878517c10e9f5741875223158` | Tree không đổi. Commit UAT-05B |

Tài liệu cũ nhắc `2daccde`, `1fdc274`, `5c1105c` hoặc `8a8b8b6` trỏ tới hash không còn trên `main`. Dùng bảng này để đối chiếu. Các tài liệu đó không bị sửa lại.

## 6. Yêu cầu GitHub Support (đã soạn, **chưa gửi**)

Kênh: https://support.github.com/contact (chọn "Remove sensitive data from a repository"). Người gửi phải là chủ repository.

> Repository: `anmeo2204/project-skills-system` (public).  
> Tôi đã rewrite lịch sử `main` để loại bỏ dữ liệu nhạy cảm, bằng `git-filter-repo`, rồi force-push. Tôi đề nghị GitHub:
>
> 1. Chạy garbage collection để xóa các object không còn được tham chiếu.
> 2. Xóa cache của các commit cũ khỏi giao diện web và API (ví dụ truy cập qua SHA trực tiếp).
> 3. Xác nhận không còn cached view hay pull-request ref (repository không có PR, fork, tag hay release).
>
> Commit cũ vẫn truy cập được qua SHA: `5c1105c1846e284659e8870386b96c3f9d1b0166`, `2daccde0fbe76d456fc4bbf440989dd3c25eff98`, `1fdc274a4c7347b2001f8f49fc33733bd404eed4`, `8a8b8b6bfcf9f39a3bd76704dfc9e90544a8e6ca`.  
> Đường dẫn bị ảnh hưởng: `docs/reports/evidence/g21-closure-antigravity/phase2-review.assistant.txt` và `phase2-review.logs.json`.  
> Loại dữ liệu: chi tiết một bản đánh giá bảo mật của dự án riêng, và một giá trị mật khẩu môi trường phát triển. Tôi không đính kèm giá trị trong yêu cầu này.  
> Lịch sử mới: `main` = `1000244eb7d054c878517c10e9f5741875223158`.

G23-GHCACHE **OPEN**. Yêu cầu ở trạng thái **NOT SUBMITTED**. Kết quả purge chỉ được ghi nhận sau khi GitHub xác nhận bằng văn bản và đã kiểm tra lại bằng API. Nếu purge chưa được xác minh trước phát hành, cần người dùng chấp nhận tường minh rủi ro tồn dư.

## 7. Yêu cầu bảo mật còn lại cho golang-core

Ghi nhận để xử lý riêng, không thực hiện trong PSS và không sửa golang-core ở lượt này:

1. Giá trị mật khẩu seed của tài khoản superuser môi trường dev đã công khai trong lịch sử PSS và được GitHub vẫn có thể phục vụ qua SHA cũ. Vô hiệu hóa hoặc đổi giá trị này ở mọi nơi nó từng được dùng.
2. Xác nhận giá trị đó chưa từng dùng ở môi trường staging hay production, và rà soát đăng nhập bất thường.
3. Với finding bảo mật của pilot: khắc phục theo mức độ ưu tiên, vì nội dung đã từng công khai.
4. Nếu seed script vẫn mã hóa cứng giá trị, thay bằng giá trị sinh ngẫu nhiên hoặc biến môi trường và thêm guard cho production.

G23-CRED **OPEN**, do chủ pilot xử lý trong phiên bảo mật riêng. Đề xuất cổng phát hành bắt buộc cần xác nhận độc lập rằng credential đã lộ không còn hợp lệ.

## 8. Backup

Vị trí `~/.pss-uat05b/` (thư mục `700`, tệp `600` cho dữ liệu nhạy cảm), không upload ở đâu.

| Tệp | Mục đích |
| --- | --- |
| `pre-rewrite-8a8b8b6….bundle` | Lịch sử gốc đầy đủ. SHA-256 `5896f8ab30ac0aa19b64b9f56831bbf55298888b3b7598b83a3fe8b301fbe529` |
| `pss-original.bundle` | Bundle ở `1fdc274` từ UAT-05B |
| `prod-mirror-8a8b8b6….git` | Mirror trước rewrite |
| `c-orig-*.txt`, `c-commit-map.txt` | Refs, tree, manifest, metadata, ánh xạ |
| `scan.py`, `cands.json` | Bộ quét và giá trị cần tìm (nhạy cảm) |

Giữ đến khi người dùng đồng ý hủy. Bundle chứa dữ liệu chưa sanitize, nên không được commit hay chia sẻ. Rollback bằng bundle **chưa được cấp quyền**.

## 9. Đồng bộ clone cũ

Clone cũ phân kỳ với `origin/main`. Không merge hay rebase vì sẽ đưa lịch sử cũ trở lại.

- **Clone không có thay đổi cần giữ:**  
  `git fetch origin && git checkout main && git reset --hard origin/main`
- **Clone có commit hoặc tệp chưa commit:** sao lưu tệp cần giữ ra ngoài, rồi clone lại:  
  `git clone git@github.com:anmeo2204/project-skills-system.git`
- Sau đó chạy `git reflog expire --expire=now --all && git gc --prune=now` để xóa object cũ khỏi bản local nếu muốn.
- Không dùng `git push --force` từ clone cũ.

Repository local của dự án đã được đồng bộ: `main` = `origin/main`, tree sạch.

## 10. Rủi ro ngoài lịch sử còn lại

- GitHub vẫn trả commit cũ qua SHA tại thời điểm xác minh UAT-05C. G23-GHCACHE còn mở.
- Bản sao bên thứ ba và bản lưu web.
- Giá trị seed dev vẫn hợp lệ nếu chưa đổi.
- Bundle local chưa sanitize.

## 11. Không thực hiện

Không rollback, không tạo tag hay publish, không sửa golang-core, không đổi Paseo config, không restart daemon, không sửa Flowly, không mở rộng scrub, không cập nhật skill global đã cài, không thêm tính năng PSS.

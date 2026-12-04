# UAT-05B History Remediation Preflight

> Cập nhật: rewrite production đã thực thi và xác minh trong [UAT-05C](UAT-05C-production-history-remediation.md). Hash commit trong tài liệu này là hash trước rewrite; xem bảng ánh xạ trong UAT-05C.

**Khuyến nghị** — **CONDITIONAL GO** cho việc rewrite production (Option B). Cần phê duyệt riêng của người dùng cho rewrite và force-push, cùng quyết định ở mục 9.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline** — `1fdc274a4c7347b2001f8f49fc33733bd404eed4`  
**Phạm vi lượt này** — chỉ chuẩn bị và kiểm chứng trong clone cô lập. Production history, remote refs, tag và release không bị thay đổi.

## 1. Quyết định của người dùng

| Mục | Quyết định |
| --- | --- |
| L1–L9 | **ACCEPTED** tường minh. Limitation kỹ thuật gốc giữ nguyên trong [UAT-05](UAT-05-final-acceptance.md#6-limitation-đã-được-user-chấp-nhận-l1l9) |
| G23-HIST | **Option B** — targeted history scrub. Chờ duyệt thực thi production |
| Flowly@Kiro ACP V3 | Vẫn deferred cho Paseo Ecosystem (L4) |
| Rewrite production, force-push, tag, publish | **Chưa được cấp quyền** |

## 2. Phạm vi chính xác

Bản đánh giá trước ghi "4 tệp". Con số đó đếm mọi tệp có chuỗi ID `F-01..F-06`. Quét lại theo nội dung cho kết quả cụ thể hơn:

| Tệp (dưới `docs/reports/evidence/g21-closure-antigravity/`) | Revision chứa chi tiết | Loại nội dung |
| --- | --- | --- |
| `phase2-review.assistant.txt` | `5c1105c`, `2daccde` | Bảng finding và/hoặc mô tả chi tiết; bản `5c1105c` còn có một giá trị dạng mật khẩu seed môi trường dev của pilot |
| `phase2-review.logs.json` | `5c1105c`, `2daccde` (cùng một blob) | Luồng log chứa nội dung trên, gồm cả giá trị dạng mật khẩu nói trên |

Hai tệp còn lại, `docs/reports/antigravity-real-task-verification.md` và `verification-matrix.json`, chỉ ghi khoảng ID `F-01..F-06` và số lượng. Không có chi tiết, nên không cần sửa.

Commit tip `1fdc274` đã sạch. Tổng cộng 2 đường dẫn, 3 blob duy nhất, 2 commit lịch sử bị ảnh hưởng.

**Đính chính:** báo cáo UAT-05 ghi "không phát hiện credential". Phép quét đó chỉ dựa trên mẫu token. Quét theo ngữ cảnh tìm thấy một giá trị dạng mật khẩu seed dev trong hai blob ở bảng trên. Giá trị này không được nhắc lại ở đâu trong tài liệu. Chủ pilot cần coi nó là đã lộ công khai và bảo đảm không dùng ở môi trường thật (mục 9).

## 3. Kiểm kê tham chiếu

| Hạng mục | Kết quả |
| --- | --- |
| Branch | 1 (`main`), không protection, không ruleset |
| Tag / Release | 0 / 0 |
| Remote refs | chỉ `refs/heads/main` |
| Pull request / Issue | 0 / 0 (nên không có `refs/pull/*`) |
| Fork | 0 |
| Star | 0 |
| Collaborator truy cập được | 1 |
| Wiki | Bật. Repo wiki không truy cập được khi chưa xác thực. **Chưa xác minh** nội dung |
| Visibility | PUBLIC |

## 4. Prerequisite

`git-filter-repo` **chưa cài** trên host (`git: 'filter-repo' is not a git command`). Tôi không cài vào host. Tôi tải script một tệp `git-filter-repo` v2.47.0 vào thư mục cô lập có quyền `700`, SHA-256 `67447413e273fc76809289111748870b6f6072f08b17efe94863a92d810b7d94`, rồi chạy trực tiếp bằng `python3`. Thực thi production nên dùng đúng tệp này.

## 5. Backup và cô lập

Vị trí: `~/.pss-uat05b/` (quyền `700`, ngoài repository, không upload).

| Mục | Giá trị |
| --- | --- |
| HEAD gốc | `1fdc274a4c7347b2001f8f49fc33733bd404eed4` |
| Tree gốc | `674044e8b92023a2d95350d00b557a9f16cf9bd1` |
| Số commit | 33 |
| Refs gốc | `refs/heads/main` (+ remote-tracking), 0 tag |
| Bundle | `pss-original.bundle`, SHA-256 `c5f24a30ede6cf485fb74c18672fcdb3e6cb636ce4420048b44dc49db3d5b177`, `git bundle verify` OK, lịch sử đầy đủ |
| Manifest tree | 281 tệp (`orig-tree-manifest.txt`) |
| Rollback | Khả thi. Bundle chứa toàn bộ lịch sử gốc. Phục hồi bằng `git clone pss-original.bundle` và force-push lại nếu cần |

Bundle chứa dữ liệu chưa sanitize. Không được đẩy lên remote hay vị trí công khai.

## 6. Kết quả dry run (clone cô lập)

Cách làm: `git-filter-repo --file-info-callback`. Với đúng hai đường dẫn ở mục 2, blob ở mọi revision được thay bằng nội dung đã sanitize đang có ở `1fdc274`. Không xóa tệp, không đụng đường dẫn khác, không đổi message, tác giả hay thời gian commit.

| Kiểm tra | Kết quả |
| --- | --- |
| 1. Chi tiết finding vắng mặt trong mọi ref | **PASS**. Blob khớp mẫu chi tiết finding giảm từ 3 xuống 0. Blob chứa giá trị mật khẩu giảm từ 2 xuống 0. Số blob reachable 514 → 511 |
| 2. Tree tip bằng bản sanitize gốc | **PASS**. Tree `674044e8…` giống hệt, manifest 281 tệp trùng |
| 3. Mã nguồn PSS và ứng dụng không đổi | **PASS**. Chỉ 2 commit có khác biệt tree, mỗi commit chỉ 2 tệp ở mục 2 |
| 4. Tài liệu và evidence không liên quan | **PASS**. 31/33 commit có tree trùng hoàn toàn |
| 5. Branch/tag | **PASS**. 1 branch, 0 tag, đủ 33 commit |
| 6. Regression | **PASS**. 8/8 OK trong clone đã rewrite |
| 7. JSON/JSONL | **PASS**. 107 tệp hợp lệ |
| 8. Báo cáo mới không chứa dữ liệu nhạy cảm | **PASS**. Không có chi tiết finding hay giá trị mật khẩu. Quét lại sau khi commit tài liệu (mục 11) |
| 9. Production không đổi | **PASS**. `HEAD` local và `refs/heads/main` trên remote vẫn là `1fdc274`. `git fsck --full` trên clone sạch |

Metadata của 33 commit (tác giả, email, thời gian, message) giống hệt bản gốc.

### Ánh xạ commit gốc → rewrite

| Gốc | Rewrite | Lý do |
| --- | --- | --- |
| `5c1105c` | `bae85e8` | Thay 2 blob |
| `2daccde` | `4033da5` | Thay 2 blob |
| `1fdc274` | `f427cc6` | Chỉ đổi hash do parent đổi; tree không đổi |
| 30 commit còn lại | Không đổi hash | |

Khi thực thi production, commit tài liệu của UAT-05B cũng đổi hash vì nằm sau `5c1105c`. Ánh xạ phải được tính lại tại HEAD lúc thực thi.

## 7. Giới hạn: những gì không thể đảm bảo xóa

Rewrite chỉ làm sạch lịch sử có thể truy cập từ ref của repository. Không thể đảm bảo:

- GitHub vẫn có thể phục vụ commit cũ qua URL SHA trực tiếp cho đến khi dọn rác. Cần yêu cầu GitHub Support purge cached view và object không còn ref.
- Bản clone, tải về, ảnh chụp hoặc cache bên thứ ba và công cụ lưu trữ web đã sao chép dữ liệu.
- Backup của chính bạn, gồm bundle ở mục 5.
- Wiki (chưa xác minh).

Không tuyên bố xóa hoàn toàn khỏi GitHub hay bản sao bên thứ ba. Vì vậy mọi dữ liệu đã từng công khai phải được coi là đã lộ.

## 8. Tác động tới clone và cộng tác viên

- Hash của `5c1105c`, `2daccde`, `1fdc274` và mọi commit sau đó đổi. Clone cũ sẽ phân kỳ. Cách xử lý: clone lại, hoặc `git fetch origin && git reset --hard origin/main` trên clone không có thay đổi cần giữ.
- Không có fork, PR hay tag nên không có nhánh phụ thuộc. Collaborator duy nhất là chủ repo.
- Các tài liệu có nhắc hash commit cũ (ví dụ `2daccde`, `1fdc274`, `5c1105c`) trỏ vào hash không còn tồn tại sau rewrite. Cần thêm một ghi chú ánh xạ hash trong commit tài liệu sau thực thi.

## 9. Kế hoạch thực thi production (chưa chạy)

**Điều kiện:** user phê duyệt rõ ràng rewrite và force-push. Dùng thư mục `~/.pss-uat05b` đã có.

```sh
set -eu
W=$HOME/.pss-uat05b
URL=git@github.com:anmeo2204/project-skills-system.git
EXPECT=<SHA main lúc phê duyệt>

# 1. Kiểm tra đồng thời: remote chưa đổi
test "$(git ls-remote $URL refs/heads/main | cut -f1)" = "$EXPECT"

# 2. Backup mới của đúng trạng thái sắp rewrite
git clone --mirror $URL $W/prod-mirror-$EXPECT.git
git -C $W/prod-mirror-$EXPECT.git bundle create $W/pre-rewrite-$EXPECT.bundle --all
git -C $W/prod-mirror-$EXPECT.git bundle verify $W/pre-rewrite-$EXPECT.bundle

# 3. Clone sạch, rewrite bằng đúng callback đã kiểm chứng (cb.py)
git clone --no-hardlinks $URL $W/exec && cd $W/exec
python3 $W/git-filter-repo --file-info-callback "$(cat $W/cb.py)" --force

# 4. Gate kiểm chứng (phải PASS hết trước khi push)
test "$(git rev-parse HEAD^{tree})" = "$(git -C $W/prod-mirror-$EXPECT.git rev-parse $EXPECT^{tree})"
LITS=$W/cands.json python3 $W/scan.py .          # kỳ vọng anchor_blobs 0, literal_blobs 0
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
git fsck --full

# 5. Push (sau khi user xác nhận lần cuối)
git remote add origin $URL
git push --force-with-lease=main:$EXPECT origin main
```

Sau khi push:

1. `git ls-remote $URL` phải chỉ có `refs/heads/main` trỏ vào HEAD đã rewrite.
2. Yêu cầu GitHub Support purge cached view và object không còn ref.
3. Chủ pilot đổi hoặc vô hiệu giá trị mật khẩu seed dev nếu nó từng dùng ở môi trường nào ngoài máy phát triển, và xác nhận finding đã khắc phục hoặc được che đúng cách.
4. Thêm một commit tài liệu ghi ánh xạ hash cũ → mới. Chạy push thường.
5. Thông báo clone lại cho mọi người có bản sao.

`~/.pss-uat05b/scan.py` và `cands.json` giữ mẫu nhận diện và giá trị cần tìm. Hai tệp này nằm ngoài repository vì tự chúng chứa dữ liệu nhạy cảm. Xóa an toàn sau khi hoàn tất.

**Rollback:** `git clone $W/pre-rewrite-$EXPECT.bundle`, rồi `git push --force-with-lease=main:<SHA rewrite> origin main`. Backup mất tác dụng sau khi bị xóa, nên không xóa trước khi người dùng xác nhận.

## 10. Blocker còn lại

1. Chưa có phê duyệt rewrite và force-push production.
2. Chưa xác minh wiki.
3. Chủ pilot cần quyết định về giá trị mật khẩu seed dev đã lộ (mục 2, 9).
4. Final Acceptance và quyền tag `v1.0.0` vẫn chờ, tách biệt khỏi báo cáo này.

## 11. Không thực hiện

Không rewrite production, không force-push, không xóa branch hay tag từ xa, không tạo tag hay publish, không sửa golang-core, không đổi Paseo config, không restart daemon, không sửa Flowly, không đẩy lịch sử đã rewrite.

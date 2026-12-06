# A4 Global Management Skill Update: Preparation và Exact Change Plan

**Trạng thái** — Đã được duyệt và thực hiện. Kết quả: [A4 Global Management Skill Update](A4-global-management-skill-update.md) (**PASS**). Nội dung bên dưới là kế hoạch gốc.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Nguồn cập nhật** — tag `v1.0.0`, commit `b5b0c7013783a7528e2e1749dad4317da9c68e59`  
**Evidence** — [inventory.json](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/a4-global-skill-update/inventory.json) · [global-to-v1.0.0.diff](https://github.com/anmeo2204/project-skills-system/blob/v1.0.2/docs/reports/evidence/a4-global-skill-update/global-to-v1.0.0.diff)

## 1. Kiểm kê hiện tại (chỉ đọc)

| Mục | Kết quả |
| --- | --- |
| Bản global | Một bản duy nhất: `~/.agents/skills/manage-project-skills/` (thư mục thật, mode 0755) |
| Tệp | `SKILL.md` (1994 byte), `references/discovery-review.md` (3158 byte), mode 0644 |
| Provenance | Khớp từng byte với bản đã cài tại [Global Management Skill Installation](global-management-skill-installation.md), tức nội dung M2 (blob `b501fbe…`, `191610d…`) |
| Bản trong provider khác | Không có. `~/.cursor/skills`, `~/.kiro/skills`, `~/.codex/skills` không chứa bản sao hay symlink cùng tên. `~/.gemini/…/skills` cũng không |
| Lockfile / metadata | Không có `.skill-lock.json` hay `skills-lock.json` ở `~/.agents`. Thư mục digest `.orca-skill-digests` chỉ theo dõi skill của Orca, không gồm skill này |
| Skill khác trong `~/.agents/skills` | 30. Hash gộp tên và nội dung (loại trừ skill đích): `1d629e001c559485cd1ebe03abd2b0bbae27491bcb2fc3ac015c6459b143def0` |

## 2. So sánh với `v1.0.0`

Cả hai tệp khác nhau. Không có tệp thêm hay thiếu. Thay đổi đến từ quy ước license ngoài (`.agents/licenses/<skill-name>.LICENSE`) đã thêm ở UAT-05.

| Tệp | SHA-256 hiện tại | SHA-256 tại `v1.0.0` | Kích thước |
| --- | --- | --- | --- |
| `SKILL.md` | `0b551e30b4cb1f13d6b50746685a02cd07ebb2aebe27b680b68892067728eb93` | `dcdd0f40c1ba22c5f2730d4a2063552b727e71a35c98cb3d033270b1badf7f30` | 1994 → 2141 |
| `references/discovery-review.md` | `25a90b7e641cd13df7752d4827c159df8522131e34e53101e4cb64631d55df46` | `8bcdfaa0163b90e6d764e812683727aeb1173de85048a6b855af6c4490dffc15` | 3158 → 4930 |

Diff đầy đủ nằm trong file evidence. Tóm tắt:

- `SKILL.md`: sửa 1 dòng (bước 4). Thêm yêu cầu xem license/notice upstream và nhu cầu lưu ngoài tại `.agents/licenses/<skill-name>.LICENSE` khi CLI không sao chép.
- `references/discovery-review.md`: sửa 1 dòng ở mục "Review tĩnh", thêm mục "Bảo toàn license bên ngoài" gồm 5 gạch đầu dòng (cài đặt, cập nhật, khôi phục, gỡ bỏ, phân phối độc lập).

Không thay đổi frontmatter, tên skill hay cấu trúc tệp. Không có script hay tệp thực thi.

## 3. Phương án cập nhật

Dùng lại cách đã kiểm chứng ở lần cài đầu: stage ngoài vùng discovery, kiểm checksum, rồi đổi tên cùng filesystem. Không dùng Skills CLI vì nó có thể tạo lockfile, symlink hoặc bản sao theo provider, vượt phạm vi một skill. Không có installer, adapter hay script mới.

### Backup (ngoài mọi thư mục discovery)

`~/.pss-a4-backup/` (mode 700, không upload).

### Lệnh chính xác (chỉ chạy sau khi được duyệt)

```sh
set -eu
PSS=<PSS_REPO>   # checkout PSS có tag v1.0.0
T=$HOME/.agents/skills/manage-project-skills
B=$HOME/.pss-a4-backup
umask 077; mkdir -p "$B/stage"; chmod 700 "$B"

# 0. Điều kiện: tag đúng SHA và bản global chưa đổi
test "$(git -C $PSS rev-parse v1.0.0^{commit})" = b5b0c7013783a7528e2e1749dad4317da9c68e59
test "$(git -C $PSS ls-remote origin 'refs/tags/v1.0.0^{}' | cut -f1)" = b5b0c7013783a7528e2e1749dad4317da9c68e59
test "$(shasum -a 256 $T/SKILL.md | cut -c1-64)" = 0b551e30b4cb1f13d6b50746685a02cd07ebb2aebe27b680b68892067728eb93
test "$(shasum -a 256 $T/references/discovery-review.md | cut -c1-64)" = 25a90b7e641cd13df7752d4827c159df8522131e34e53101e4cb64631d55df46
test ! -e "$B/manage-project-skills.pre-v1.0.0"

# 1. Backup và snapshot các skill khác
cp -Rp "$T" "$B/manage-project-skills.pre-v1.0.0"
diff -r "$T" "$B/manage-project-skills.pre-v1.0.0"
(cd ~/.agents/skills && find . -path ./manage-project-skills -prune -o \( -type f -o -type l \) -print | sort | while read f; do if [ -L "$f" ]; then echo "L $f $(readlink $f)"; else echo "F $f $(shasum -a 256 "$f"|cut -c1-64)"; fi; done | shasum -a 256 | cut -c1-64) > "$B/others.before"

# 2. Stage từ tag, kiểm checksum
git -C $PSS archive v1.0.0 .agents/skills/manage-project-skills | tar -x -C "$B/stage"
S="$B/stage/.agents/skills/manage-project-skills"
test "$(shasum -a 256 $S/SKILL.md | cut -c1-64)" = dcdd0f40c1ba22c5f2730d4a2063552b727e71a35c98cb3d033270b1badf7f30
test "$(shasum -a 256 $S/references/discovery-review.md | cut -c1-64)" = 8bcdfaa0163b90e6d764e812683727aeb1173de85048a6b855af6c4490dffc15
test "$(find $S -type f | wc -l | tr -d ' ')" = 2

# 3. Đổi tên cùng filesystem (hai bước, mỗi bước nguyên tử)
chmod 755 "$S" "$S/references"; chmod 644 "$S/SKILL.md" "$S/references/discovery-review.md"
mv "$T" "$B/replaced-live"
mv "$S" "$T"

# 4. Kiểm sau cập nhật (mục 4)
```

Cửa sổ không có skill giữa hai lệnh `mv` rất ngắn. Nếu cần tránh, thay bằng ghi đè hai tệp tại chỗ, đổi lại hậu quả là hai tệp không được thay nguyên tử cùng lúc.

### Rollback

Chỉ chạy khi kiểm sau cập nhật thất bại, và phải báo cáo trước:

```sh
mv "$T" "$B/failed-v1.0.0" && cp -Rp "$B/manage-project-skills.pre-v1.0.0" "$T"
# xác minh SHA-256 về giá trị "hiện tại" ở mục 2 và hash others.before
```

Bản trước cập nhật giữ nguyên tại `$B` cho đến khi bạn đồng ý hủy.

## 4. Kế hoạch xác minh sau cập nhật

**Nội dung và phạm vi**

1. SHA-256 hai tệp khớp cột `v1.0.0` ở mục 2. Hai tệp, mode 0755/0644.
2. Hash gộp các skill khác bằng `1d629e00…def0` (không đổi).
3. Không có bản sao hay symlink mới ở `~/.cursor`, `~/.kiro`, `~/.codex`, `~/.gemini`. Không đổi cấu hình provider hay Paseo.

**Native discovery**: bản cũ không chứa chuỗi `.agents/licenses/<skill-name>.LICENSE`, bản mới có. Dùng chuỗi này làm dấu phân biệt. Mỗi provider chạy một phiên mới, chỉ đọc, trong fixture cô lập có `AGENTS.md` và `.agents/` rỗng, theo cách đã dùng ở [bản xác minh trước](global-management-skill-extended-verification.md). Mỗi phiên phải chọn skill từ catalog, đọc đúng đường dẫn canonical, và trích chính xác câu chứa chuỗi dấu hiệu ở bước 4.

| Provider | Cách kiểm tra | Tiêu chí PASS |
| --- | --- | --- |
| Codex CLI | `skills/list` scope user, rồi một lượt đọc skill | Đúng 1 mục, đúng đường dẫn, trích được chuỗi |
| Cursor Agent | Catalog không dùng tool, rồi một lượt đọc skill | Đúng 1 dòng canonical, trích được chuỗi |
| Kiro CLI (native) | Phiên mới native, không qua Paseo | Liệt kê và tải skill, trích được chuỗi |
| Antigravity CLI | Phiên mới, quyền đọc theo session như lần trước, tránh `--mode plan` | Tải skill bằng `read_file`, trích được chuỗi |

Giới hạn đã chấp nhận (L1–L9) vẫn áp dụng. Kiro qua Paseo production không nằm trong phép thử. Không mở lại UAT.

## 5. Rủi ro

| Rủi ro | Giảm thiểu |
| --- | --- |
| Skill vắng mặt ngắn giữa hai `mv` | Cửa sổ rất ngắn. Chạy khi không có phiên agent đang dùng skill |
| Phiên agent đang mở giữ catalog cũ | Kiểm bằng phiên mới. Phiên cũ nhận nội dung mới ở lần khởi động tiếp theo |
| Công cụ khác (ví dụ Orca) ghi vào `~/.agents/skills` đúng lúc | Kiểm hash các skill khác trước và sau |
| Backup nằm trong thư mục discovery gây trùng entry | Backup ở `~/.pss-a4-backup/`, ngoài mọi thư mục skill |

## 6. Cần bạn duyệt

- Phạm vi: ghi vào `~/.agents/skills/manage-project-skills/` (2 tệp) và tạo `~/.pss-a4-backup/`.
- Cách cập nhật: stage + `mv` (mặc định) hoặc ghi đè tại chỗ.
- Cho phép chạy 4 phiên native discovery ở mục 4.
- Cho phép rollback tự động nếu kiểm tra thất bại (kèm báo cáo), hoặc dừng chờ bạn.

## 7. Không thực hiện

Không thay đổi global filesystem, các skill khác, cấu hình provider hay Paseo. Không tạo symlink, adapter hay installer.

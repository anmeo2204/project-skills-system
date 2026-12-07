# Cursor Project Skills — Native Discovery vs `paths` frontmatter

**Ngày** — 2026-12-07 (Asia/Ho_Chi_Minh)  
**Phạm vi** — Bảo trì được duyệt: chẩn đoán Native Discovery Project Skills trên Cursor CLI native và Paseo Direct Agent tại `golang-core`; cập nhật tài liệu/backlog. Không sửa nguồn `golang-core`. Không tạo ánh xạ `.cursor/skills`. Không commit/push.  
**Runtime** — Cursor Agent `2026.12.02-8b70b6c` (binary phiên bản dưới `~/.local/share/cursor-agent/versions/…`; alias PATH `cursor-agent` trỏ Grok `2.0.9` và **không** dùng cho phép đo). Paseo Desktop CLI `0.18.1`.  
**Kết luận** — **Gap có bằng chứng, không phải thiếu bước inject của PSS.** Project Skills dưới `.agents/skills/` vẫn canonical trên disk. Cursor **có** native-discover skill project **không** có `paths` vào `<agent_skills>`. Cùng runtime **không** đưa skill có `paths:` (ví dụ `**/*.go`) vào native catalog session — kể cả sau khi Read một tệp `.go`. Global `manage-project-skills` vẫn PRESENT.

## 1. Hiện tượng gốc (pilot)

Trên `golang-core`, inventory filesystem / `skills-lock.json` có `golang-database`, `golang-security`, `golang-troubleshooting`. Phiên Agent Runtime báo:

| Chiều | Kết quả pilot |
| --- | --- |
| Native discovery | PARTIAL — Global OK, Project FAIL |
| Skill selection | FAIL khi phụ thuộc catalog |
| Loading Global `manage-project-skills` | PASS |
| Inventory filesystem Project Skills | PASS |

## 2. Phép đo

Prompt catalog cấm Glob/Grep/find/ls/Shell/Read để “tìm skill trên disk”. Marker `NATIVE_CATALOG_PROBE_DONE`.

| Ca | Workspace | Cách chạy | manage-project-skills | golang-* / paths probe | Unscoped project probe |
| --- | --- | --- | --- | --- | --- |
| A | `golang-core` Git root | Cursor CLI `--mode ask --sandbox enabled --print --output-format stream-json` | PRESENT | ABSENT_FROM_NATIVE_CATALOG (×3) | — |
| B | `golang-core` | Như A, sau khi Read một `.go` | PRESENT | ABSENT (×3) | — |
| C | Fixture `/tmp` | Cursor CLI; skill `pss-native-probe` **không** `paths` | PRESENT | — | PRESENT |
| D | Cùng fixture | `pss-paths-probe` có `paths: ["**/*.go"]` | PRESENT | ABSENT | — |
| E | Cùng fixture | Sau Read `pkg/demo.go` | PRESENT | `pss-paths-probe` vẫn ABSENT | `pss-native-probe` PRESENT |
| F | `golang-core` workspace Paseo `wks_6f342e6b2d61a3d6` | `paseo run --provider cursor --workspace … --mode ask` | PRESENT | ABSENT (×3) | — |

Ca A–E: **0** tool filesystem dùng để phát hiện skill (stream chỉ thinking/assistant; ca B/E có Read đúng tệp `.go` theo CONTEXT_SETUP, không quét `.agents/skills`).

### Frontmatter pilot (rút gọn)

Cả ba skill `golang-*` đều có:

```yaml
paths:
  - "**/*.go"
```

cùng các trường không chuẩn Agent Skills tối thiểu (`allowed-tools`, `user-invocable`, `metadata.openclaw`, …). Control fixture chứng minh **`paths` đủ để ABSENT**; skill tối thiểu chỉ `name`+`description` thì PRESENT.

## 3. Phân loại theo hợp đồng PSS

| Giả thuyết | Kết quả |
| --- | --- |
| PSS “chỉ canonical trên disk”, không kỳ vọng catalog | **Bác** — G06/`provider-setup` kỳ vọng Cursor inject `.agents/skills/` vào catalog |
| Thiếu bước pipeline PSS đẩy lock → catalog | **Bác** — không có bước đó; materialize disk là đủ cho unscoped skill |
| Chỉ lỗi Paseo Direct Agent | **Bác** — Cursor CLI native cùng FAIL với skill có `paths` |
| Sai CWD / thiếu file trên disk | **Bác** — inventory PASS; fixture unscoped PRESENT cùng máy/runtime |
| Mapping `.cursor/skills` sẽ khắc phục | **Không đề xuất** — nguyên nhân là `paths` trên skill body, không phải thiếu path project thứ hai |
| G06 UAT-01 bị vô hiệu hoàn toàn | **Không** — G06 đo probe **unscoped**; ca C tái xác nhận unscoped project skill vẫn PRESENT |

**Root cause đo được:** Cursor Agent Runtime (bề mặt CLI/ACP đã đo, bản `2026.12.02-8b70b6c`) **không inject** Project Skills có frontmatter `paths` vào native session catalog `<agent_skills>`, trong khi vẫn inject skill project/user không có `paths`.

## 4. Paseo methodology note

Khi gọi `paseo run --cwd <golang-core>` từ phiên agent đã gắn workspace PSS, Paseo **giữ** cwd workspace caller (`project-skills-system`) và bỏ qua `--cwd`. Phải dùng `--workspace <golang-core-workspace-id>` (hoặc chạy trong workspace đó) để đo đúng project. Đây là lưu ý phương pháp verify, không phải root cause ABSENT của `golang-*`.

## 5. Tiêu chí PASS (cập nhật thực dụng)

### Native discovery — unscoped Project Skill

PASS khi phiên mới, cùng agent/version/cwd Git root:

1. Catalog/`<agent_skills>` liệt kê skill dưới `.agents/skills/<name>/`  
2. Không cần Glob/Shell/Read để “biết” skill tồn tại  
3. Global user-scope vẫn phân biệt được

### Native discovery — path-scoped Project Skill trên Cursor (bề mặt đã đo)

Với skill có `paths:`:

- **Không** kỳ vọng PRESENT trong `<agent_skills>` trên Cursor Agent CLI/ACP `2026.12.02-8b70b6c` (FAIL tái lập được).  
- Inventory filesystem / lock vẫn có thể PASS độc lập.  
- Skill selection theo description **qua catalog** trên bề mặt này: **FAIL** cho đến khi upstream Cursor đổi hành vi hoặc skill bỏ/`paths` được nới theo quyết định project.

### Checklist verify nhanh cho project

1. `head` frontmatter: có `paths:` không?  
2. Probe catalog cấm filesystem tools.  
3. Nếu unscoped PRESENT mà paths ABSENT → khớp limitation này, không phải “PSS chưa cài”.  
4. Đo Cursor bằng binary phiên bản thật; không dùng alias Grok.  
5. Đo Paseo bằng `--workspace` đúng project.

## 6. Evidence (sanitized)

Raw streams dưới `/tmp/pss-cursor-project-discovery-20261207/` trên máy đo (không đưa toàn bộ stream vào git):

| Tệp | Nội dung |
| --- | --- |
| `cursor-cli.catalog.txt` | Ca A — Global PRESENT; ba `golang-*` ABSENT |
| `cursor-cli-with-go.catalog.txt` | Ca B — vẫn ABSENT sau Read `.go` |
| `fixture-cli.catalog.txt` | Ca C/D — unscoped PRESENT; paths ABSENT |
| `fixture-with-go.catalog.txt` | Ca E — paths vẫn ABSENT |
| `paseo-cursor-ws-golang.logs.json` | Ca F — cùng kết luận qua Paseo workspace golang-core |

## 7. Hành động tài liệu (lượt này)

- Cập nhật [provider-setup](../provider-setup.md#cursor), [user-guide](../user-guide.md#giới-hạn-đã-biết), [compatibility-backlog](compatibility-backlog.md), [workspace](../workspace.md).  
- **Không** mở mapping provider.  
- **Không** hạ G06 unscoped xuống FAIL.

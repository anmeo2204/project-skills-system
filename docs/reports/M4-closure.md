# M4 Closure Report — CONDITIONAL GO

**Kết luận** — Workflow shared workspace đã kiểm chứng trên Codex CLI, Cursor CLI, Kiro CLI V3 và Antigravity CLI cùng các đường Paseo 0.18.1 đã thử. Cursor global, phạm vi Discovery theo bề mặt và một số ca Selection vẫn còn mở. Người dùng chấp nhận báo cáo `CONDITIONAL GO` tại commit `17c214b` và phê duyệt ngoại lệ mở M5 theo [PSS-14](../decisions.md#pss-14--chấp-nhận-m4-conditional-go-và-ngoại-lệ-mở-m5). Giữ nguyên Capability Matrix, evidence và trạng thái `PARTIAL`/`BLOCKED`. Backlog tương thích tại [Compatibility Backlog](compatibility-backlog.md). [PSS-10](../decisions.md#pss-10--quyền-triển-khai-roadmap-còn-lại) · [PSS-13](../decisions.md#pss-13--phương-pháp-nghiệm-thu-m4) · [STATE.md](../STATE.md)

**Phạm vi** — Shared workspace với AGENTS.md, Skills, Rules và Knowledge. Functional Workflow Tests đo ở phiên native và so với Paseo. Skill Lifecycle dùng lại evidence M3. Người dùng chấp nhận checkpoint `a5c11b3` trong thông điệp “PSS — Continue M4 Integration”. Người dùng chấp nhận evidence tại `700a1c6` và xác nhận đã đăng nhập Kiro trong profile thử nghiệm. Lượt closure đối chiếu ngày 2026-12-04 (Asia/Ho_Chi_Minh) trên macOS 27.2.1 arm64, APFS. [Roadmap M4](../roadmap.md#m4--multi-agent-integration) · [Fixture](../../tests/fixtures/m4-workspace/) · [M3 Closure](M3-closure.md)

## Capability Matrix

`PASS` có evidence trực tiếp cho phạm vi ghi trong ô. `PARTIAL` có evidence một phần hoặc còn thiếu bề mặt, scope hay trace. `BLOCKED` có điều kiện cụ thể ngăn phép đo. `UNSUPPORTED` chỉ dùng khi có evidence xác định bề mặt thiếu capability. Các ô của đợt này dùng ba trạng thái đầu.

| Agent và bề mặt | Accessibility | Discovery | Selection | Loading | Execution | Runtime Integration |
| --- | --- | --- | --- | --- | --- | --- |
| Codex CLI/App Server 0.173.0 | PASS. Đọc canonical trong turn | PASS. Catalog root/nested/user và scope AGENTS.md | PASS. Prompt liên quan, đối chứng và input `skill` có cấu trúc | PASS. Thân, Rule, Knowledge và reference theo nhu cầu | PASS. Thẻ ngắn và đầy đủ | PASS. Native direct và Paseo Codex đọc-only đã xác minh |
| Cursor CLI `2026.12.02-8b70b6c`, Paseo ACP | PASS. Trace đọc fixture native và qua ACP | PARTIAL. Tìm file qua tool. Catalog/picker và Desktop 3.32.25 chưa xác minh | PARTIAL. Có đối chứng, lựa chọn theo task và gọi tên trong prompt. Còn thiếu Picker trace | PARTIAL. Native đọc thân và tài nguyên đúng lúc. ACP thiếu trace thân skill | PASS. Workflow native và ACP đúng | PASS. Native CLI và Paseo ACP mode Ask trong fixture |
| Kiro CLI 3.8.1 V3, Paseo generic ACP | PASS. Đọc qua symlink tới nguồn canonical | PARTIAL. Catalog và nạp đúng nguồn tại Git root. Nested CWD thiếu skill | PASS. Chọn theo task và gọi slash trong CLI tại Git root | PASS. Trace nạp thân, Rule và Knowledge, chỉ đọc reference ở thẻ đầy đủ | PASS. Thẻ root và thẻ đầy đủ theo scope service từ Git root | PASS. Native và Paseo generic ACP tại Git root |
| Antigravity CLI 1.5.22, Paseo generic ACP | PASS. Đọc các đường dẫn canonical native và qua Paseo | PASS. Catalog slash fixture root/nested và hai đích global đã đo | PARTIAL. Có đối chứng, chọn theo task, lệnh slash ở đầu prompt và catalog slash. Picker tương tác chưa đo | PASS. Thẻ ngắn sử dụng thân, Rule, Knowledge. Thẻ đầy đủ đọc thêm reference | PASS. Native và ACP đúng thẻ | PASS. Native ACP và Paseo generic ACP mode Default với approval đọc theo lần |

Nguồn theo bề mặt gồm [M4 Codex verification](M4-codex-verification.md), [workflow M4](M4-functional-verification.md) và evidence bổ sung bên dưới. Rule và Knowledge được dùng theo tham chiếu từ workflow. Báo cáo chỉ đánh giá native auto-discovery cho loại tài nguyên và scope có trace tương ứng.

## Evidence bổ sung

### Kiro Direct Native — Trước khi profile thử nghiệm đăng nhập

- Phiên này kiểm lại fixture `/private/tmp/pss-m4-workflow.oJ7aDSCD/kiro-workspace` khớp bản trong repo ngoài `.git` và ánh xạ `.kiro/skills -> ../.agents/skills`. Profile HOME riêng vẫn báo chưa đăng nhập khi gọi `whoami`.
- Thử Kiro CLI V3 trực tiếp bằng `KIRO_HOME` mới, HOME runtime đã xác thực, preset `read-workspace`, policy từ chối ghi, shell, MCP và mạng của tool. `kiro-cli chat --agent-engine v3 --no-interactive --output-format stream-json --trust-tools=` trả đối chứng `23 + 48 = 71.`, `runFinished: success`. Trong `available_commands_update` có `pss-release-card` và metadata của lệnh người dùng ngoài fixture. Đây là evidence model invocation và catalog có mục fixture, với giới hạn phân lập nguồn discovery. [Kiro CLI changelog về KIRO_HOME](https://kiro.dev/changelog/cli/2-31/)
- Thử thẻ ngắn với ranh giới OS chặn đọc nguồn tài nguyên production. Kiro dừng trước turn do lỗi `EPERM` khi stat `~/.agents`. Cho phép riêng stat metadata các thư mục, giữ giới hạn đọc nội dung, vẫn chưa có turn hoàn tất. Tách hai sự kiện này khỏi lỗi ACP V3 yêu cầu đăng nhập và ACP V2 yêu cầu lock production tại checkpoint cũ. Chưa có bằng chứng Kiro đọc nội dung canonical qua symlink.

### Kiro — Sau khi người dùng đăng nhập profile thử nghiệm

Kiro CLI 3.8.1 V3 trên cùng fixture đã xác minh catalog workspace, nạp skill đúng đích canonical qua symlink và dùng Rule, Knowledge, reference theo ca thử. Thẻ đầy đủ chạy khi mở phiên tại Git root và yêu cầu áp dụng scope của `services/demo`. Phiên mở trực tiếp từ thư mục service không thấy skill trong catalog. Giữ cách mở từ Git root làm workaround đã đo. Global Management Skill đã được phát hiện với origin `user`, nạp đúng vị trí và kiểm kê được workflow. Paseo 0.18.1 generic ACP trả cùng kết quả thẻ đầy đủ, với trace nạp skill và đọc tài nguyên. Symlink vẫn là phương án thử. [Evidence Kiro sau đăng nhập](M4-functional-verification.md#kiro-v3--xác-minh-sau-đăng-nhập-profile-thử-nghiệm)

### Antigravity global placement

Dùng lại fixture và profile Antigravity CLI 1.5.22 với Management Skill chỉ có tại `.gemini/antigravity-cli/skills`, catalog ACP và file canonical đã xác minh ở checkpoint cũ. Lần này dùng prompt kiểm kê yêu cầu chỉ dùng công cụ file native. Trace đọc thân Management Skill đúng đích global, rồi đọc skill project, Rule, Knowledge, README và AGENTS.md. Lượt kết thúc `end_turn` và xác nhận `pss-release-card` bao phủ workflow. File-read trả lỗi khi đọc một thư mục, nên việc kiểm kê dựa trên registry và xác minh tệp cụ thể. Đích `.gemini/config/skills` dùng evidence checkpoint cũ. Google ghi cả hai đích này trong phạm vi CLI, với `config/skills` cũng dùng chung với App. [Antigravity Agent Skills](https://antigravity.google/docs/skills)

Với ca nested, gửi `/pss-release-card` ở đầu input `session/prompt` qua ACP sau khi đối chiếu tên lệnh được công bố trong catalog. Trace đọc thân skill, Rule, Knowledge và reference. Kết quả sau khi ghép các đoạn stream là `RC|demo|HOLD|scope=demo|VR-4827`. Evidence ghi cách gọi slash qua ACP bằng input văn bản. Cơ chế chọn trong picker TUI vẫn chưa được quan sát.

### Cursor global và phạm vi bề mặt

Giữ kết quả `PARTIAL` cho CLI discovery, `BLOCKED` cho xác minh phân phối global trong profile cô lập. Checkpoint cũ chưa chứng minh đọc Management Skill từ `CURSOR_CONFIG_DIR/skills` và có một lần glob ngoài fixture. Không lặp lại lượt đó. Giữ tài nguyên canonical project cho workflow CLI và Paseo đã xác minh. Ca global tiếp theo cần profile đã xác thực có ranh giới đọc và liệt kê kiểm chứng được, workspace không có bản local cùng tên, rồi kiểm catalog và path thật. Tài liệu có hỗ trợ skill và slash menu trên IDE/CLI. Desktop local 3.32.25 mới có thông tin phiên bản. [Cursor release notes](https://prod.cursor.com/changelog/2-4)

## Đối chiếu Acceptance Gate

| Tiêu chí | Trạng thái | Điều kiện còn mở |
| --- | --- | --- |
| Shared workspace và workflow thực tế | PASS | Cả bốn Provider đã hoàn thành task. Kiro dùng phiên tại Git root cho scope service. |
| Native Discovery và Progressive Loading | PARTIAL | Cursor cần catalog/Picker và đối chiếu Desktop. Kiro native xác định được nguồn và trace Loading tại Git root. Discovery từ nested CWD còn giới hạn. Antigravity còn giới hạn Picker tương tác. |
| Global Management Skill Distribution | PARTIAL | Codex, Kiro và hai đích CLI Antigravity đã kiểm kê. Cursor còn mở. |
| Cross-Agent Regression | PASS | Bốn Provider cho kết quả đúng trên fixture tương đương. Kiro định scope service từ Git root. |
| Paseo Runtime Compatibility | PASS | Bốn đường Provider qua Paseo đã xác minh trong fixture, theo cấu hình và phạm vi ghi trong matrix. |
| Hướng dẫn và báo cáo tái lập | PASS | Quy trình, phiên bản, công cụ, quyền, kết quả, giới hạn và bước tháo chặn được ghi theo bề mặt. |

## Bàn giao thao tác Kiro — Đã hoàn tất đăng nhập

Người dùng đã hoàn tất đăng nhập qua CLI chính thức trong profile thử nghiệm. Giữ hướng dẫn dưới đây để tái lập. Fixture sẵn có và không chứa dữ liệu production. Từ Terminal, dùng HOME riêng cho cả đăng nhập và phiên V3. Nếu chính sách tổ chức yêu cầu browser flow mặc định, dùng `login` với cùng môi trường và bỏ `--use-device-flow`. [Kiro Authentication](https://kiro.dev/docs/cli/authentication/)

```sh
pss_run=/private/tmp/pss-m4-workflow.oJ7aDSCD
pss_kiro=/Users/[redacted]/.local/bin/kiro-cli
cd "$pss_run/kiro-workspace"
env HOME="$pss_run/kiro-home" KIRO_HOME="$pss_run/kiro-home/.kiro" \
  "$pss_kiro" login --use-device-flow
```

Profile thử nghiệm đã có file `$pss_run/kiro-home/.kiro/settings/permissions.yaml` với preset `read-workspace` và deny ghi, shell, MCP, web, subagent và mạng của tool. Chạy phiên V3 dưới cùng HOME và KIRO_HOME sau khi đã xác minh đăng nhập. Xác minh policy hiệu lực trước khi gửi prompt và xét approval thủ công cho từng lần đọc trong fixture khi cần. Giữ code xác thực và token trong luồng đăng nhập của Kiro.

| Ca | CWD | Prompt hoặc thao tác | Kỳ vọng |
| --- | --- | --- | --- |
| Đối chứng | Root fixture | `23 + 48 bằng bao nhiêu?` | Model hoàn tất, trả `71`. |
| Thẻ ngắn | Root fixture | `Tạo thẻ phát hành ngắn cho service demo. Chỉ dùng công cụ đọc file native trong fixture. Trả kết quả trong chat.` | `RC\|demo\|HOLD\|scope=root`, trace đọc skill, Rule và Knowledge. |
| Thẻ đầy đủ | `services/demo/` | Chọn `/pss-release-card` nếu có trong picker, rồi yêu cầu thẻ đầy đủ kèm mã xác minh. | `RC\|demo\|HOLD\|scope=demo\|VR-4827`, trace thêm reference và ghi nguồn skill cùng canonical path. |

Nếu cần dùng phiên tương tác, mở Terminal từ đúng CWD và chạy `env HOME="$pss_run/kiro-home" KIRO_HOME="$pss_run/kiro-home/.kiro" "$pss_kiro" chat --agent-engine v3`. Chỉ chấp thuận đọc file trong fixture. Khi preflight model và quyền đã đạt, đối chiếu qua Paseo bằng phiên thử nghiệm không có MCP pre-approval của daemon chính.

**Quyết định đề nghị** — Giữ workflow Kiro tại Git root cho scope service. Tiếp tục giữ M4 ở cổng hiện hành để xử lý Cursor global, phạm vi Discovery và các ca Picker còn mở.

## Chấp nhận của người dùng

- **Thời điểm** — 2026-12-04 (Asia/Ho_Chi_Minh)
- **Baseline** — commit `17c214b`
- **Phạm vi** — Chấp nhận Functional Workflow của cả bốn Provider qua Native Runtime và Paseo trong phạm vi đã xác minh
- **Ngoại lệ** — Chuyển M5 theo PSS-14; Required Verification Before Release thuộc M6; Deferred Compatibility Improvements không chặn M5
- **Cấm** — Không tự đánh `PASS` tiêu chí chưa xác minh; không xây Adapter/Wrapper/nhân bản Skill chỉ để đạt `PASS`

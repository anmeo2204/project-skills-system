# M5 Verification — Rules & Knowledge

Ngày 2026-12-04 (Asia/Ho_Chi_Minh) · macOS Darwin 27.2.0 arm64 · Python 3.15.2 · checkout bắt đầu từ `17c214b`. [Quy trình](../rules-knowledge.md) · [Công cụ](../../tools/rules_knowledge.py)

## Kiểm thử tự động

`python3 -B -m unittest discover -s tests -v` → 7/7 OK, gồm 3 ca Rules/Knowledge và 4 ca Workspace.

## Inventory và Initialization

Trên repository PSS:

```text
rule	development	scope=.	bytes=264
knowledge	pss	source=docs/roadmap.md	reviewed=2026-12-04	bytes=220
summary	rules=1	knowledge=1
```

Trên fixture `tests/fixtures/m5-workspace`:

```text
rule	api	scope=services/api/**
rule	web	scope=services/web/**
knowledge	stack	source=README.md	reviewed=2026-12-04
summary	rules=2	knowledge=1
```

Khởi tạo trên project tạm đã resolve: `init-rule sample` và `init-knowledge notes` tạo tệp từ mẫu. Chạy lại trả `exists` và giữ nguyên checksum (`2279065101` cho rule, `1936026179` cho knowledge).

## Conflict Detection

- Fixture sạch: `conflicts` → `summary findings=0`, exit 0.
- Fixture `tests/fixtures/m5-conflict`: `overlap services/api/**|services/api/**` giữa `api.md` và `api-strict.md`, exit 1.
- Repository PSS: `findings=0`.

## Knowledge Freshness

- Fixture sạch và repository: `fresh`, exit 0.
- Fixture `tests/fixtures/m5-stale`: `stale legacy reviewed=2020-01-01`, exit 1.

## AGENTS.md Maintenance

- Repository và `m5-workspace`: `agents-check` báo `present` cho `.agents/rules`, `.agents/knowledge`, `.agents/skills`.
- Unit test xác nhận thiếu tham chiếu trả `missing-ref` và không ghi đè `AGENTS.md`.

## Context Optimization

Repository PSS:

```text
compare	progressive-entry+metadata	tokens≈604
compare	eager-all-bodies	tokens≈1224
compare	potential-save	tokens≈620	ratio≈0.51
```

Fixture M5:

```text
compare	progressive-entry+metadata	tokens≈56
compare	eager-all-bodies	tokens≈141
compare	potential-save	tokens≈85	ratio≈0.60
```

Biên bản xác nhận lớp metadata nhỏ hơn tổng thân tài nguyên khi nạp hết.

## Giới hạn

Phát hiện xung đột là cấu trúc theo `Scope`. Xung đột ngữ nghĩa cần người xem xét. Ước lượng token dùng khoảng 4 bytes/token.

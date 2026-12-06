# Quy trình hoạt động PSS

```mermaid
flowchart LR
  A[1. Khởi tạo workspace] --> B[2. Rules & Knowledge] --> C[3. Skills] --> D[4. Agent làm việc]
  D --> E[5. Bảo trì] --> C
```

## 1. Khởi tạo workspace

```mermaid
flowchart LR
  A[clone PSS v1.0.2] --> B[workspace.py inspect]
  B --> C{conflict?}
  C -- có --> D[sửa đường dẫn xung đột] --> B
  C -- không --> E[workspace.py initialize] --> F[inspect: 5 mục present]
```

`initialize` chỉ tạo phần còn thiếu (`AGENTS.md`, `.agents/skills`, `.agents/rules`, `.agents/knowledge`) và không ghi đè tệp có sẵn. [Hướng dẫn sử dụng](user-guide.md#quick-start)

## 2. Rules & Knowledge

```mermaid
flowchart LR
  R[init-rule: điền Scope / Applies] --> I
  K[init-knowledge: điền Source / Reviewed] --> I
  I[inventory] --> C[conflicts] --> F[freshness] --> G[agents-check] --> X[context]
```

Mọi lệnh thuộc `tools/rules_knowledge.py`. [Rules & Knowledge](rules-knowledge.md)

## 3. Skills: hai pha có cổng duyệt

```mermaid
flowchart TD
  subgraph P1[Pha 1: chỉ đọc]
    S[Nhận diện stack từ manifest, lockfile] --> A[Đánh giá 9 năng lực: Đủ / Một phần / Thiếu]
    A --> D{Cần Skill ngoài hoặc khảo sát stack?}
    D -- có --> F[Tra skills.sh, review tĩnh] --> Q
    D -- không --> Q[Quyết định: Install / Improve / Keep / Reject / Defer]
    Q --> H[Hỏi duyệt từng thao tác và đường dẫn, rồi DỪNG]
  end
  H -- người dùng đồng ý ở lượt sau --> P2
  subgraph P2[Pha 2: áp dụng]
    N[Snapshot] --> T[Diễn tập trên fixture] --> W[skills add / init] --> V[So hash, lock, diff]
  end
```

Câu chung như “cứ thêm skill phù hợp” không phải phê duyệt. [Management Skill](../.agents/skills/manage-project-skills/SKILL.md) · [Skill Lifecycle](skill-lifecycle.md)

## 4. Agent làm việc hằng ngày

```mermaid
flowchart LR
  G[Mở Git root] --> A[AGENTS.md] --> R[Rules theo đường dẫn] --> K[Knowledge theo chủ đề] --> M[Metadata Skill] --> B[Đọc SKILL.md khi cần]
```

Áp dụng cho Codex, Cursor, Kiro và Antigravity. [Provider setup](provider-setup.md)

## 5. Bảo trì

```mermaid
flowchart LR
  C[skills check --project] --> X{Có thay đổi?}
  F[freshness] --> X
  V[Stack hoặc phiên bản đổi] --> X
  X -- có --> P[Chạy lại Pha 1 ở chế độ maintenance]
  X -- không --> N[Giữ nguyên]
```

[Maintenance Policy](maintenance.md)

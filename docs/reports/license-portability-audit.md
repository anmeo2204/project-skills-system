# License and Portability Audit — golang-security v1.2.2

**Kết luận** — **RESOLVED / PASS** sau remediation đã xác minh trên `golang-core` (`master` @ `e98c9b7ac1f33b64f1c8e471a6746742443c443e`). Báo cáo ban đầu bên dưới (tại baseline `5c1105c`) được giữ nguyên lịch sử; xem [Mục 8 — Closure (UAT-05)](#8-closure-uat-05--golang-core-remediation-verified) cho kết quả cuối cùng.  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `5c1105c` (audit ban đầu) → `2daccde` (UAT-05 closure)  
**Package** — `.agents/skills/golang-security` on golang-core · frontmatter version `1.2.2` · author `samber`

Evidence: [`v1.0.2:docs/reports/evidence/license-portability/`](https://github.com/anmeo2204/project-skills-system/tree/v1.0.2/docs/reports/evidence/license-portability/)

## 1. Upstream license

| Check | Result |
| --- | --- |
| Upstream repository | `https://github.com/samber/cc-skills-golang` (MIT) |
| Copyright notice | `Copyright (c) 2026 Samuel Berthe` |
| Upstream `LICENSE` file | Present in upstream repo; copy retained in evidence as `upstream-LICENSE.txt` |
| Skill frontmatter `license:` | `MIT` |

## 2. Preservation in installed package

| Artifact | Pilot install | Isolated `skills` CLI reinstall |
| --- | --- | --- |
| `SKILL.md` | Present | Present — **SHA-256 match** with pilot |
| `references/` + `evals/` | Present | Present |
| `LICENSE` inside skill directory | **Absent** | **Absent** (same behavior from official CLI `--copy`) |

Official `npx skills add … --copy` installs skill content without copying the repository-root `LICENSE` into `.agents/skills/golang-security/`. Notice preservation today relies on frontmatter `license: MIT` plus upstream repository LICENSE. **Proposed** golang-core remediation (needs approval): add a preserved `LICENSE` (or `NOTICE`) beside the skill if project policy requires the copyright notice file adjacent to redistributed substantial portions.

## 3. `skills-lock.json` inspection

**Pilot (current):**

```json
{
  "skills": {
    "golang-security": {
      "computedHash": "050d04076da4c392e80620b26688de64aab74da46f486f1fc784fa8a2f3b0444",
      "source": "../../../../..<TMP_INSTALL>/repo",
      "sourceType": "local"
    }
  },
  "version": 2
}
```

| Issue | Assessment |
| --- | --- |
| Machine-specific / temporary source path | **Yes** — relative path into `/tmp/…` install snapshot |
| Portable across machines/CI | **No** |
| Matches upstream skills CLI GitHub lock shape | **No** |

**Isolated portable lock (skills CLI):**

```json
{
  "skills": {
    "golang-security": {
      "commit": "545e9d9aaf00df6a5ac8ff6c7bb3f977a6621bbf",
      "computedHash": "050d04076da4c392e80620b26688de64aab74da46f486f1fc784fa8a2f3b0444",
      "installMode": "copy",
      "skillPath": "skills/golang-security/SKILL.md",
      "source": "samber/cc-skills-golang",
      "sourceType": "github"
    }
  },
  "version": 2
}
```

`computedHash` matches pilot. No custom lockfile format invented.

## 4. Supported portable install / update (upstream skills CLI only)

| Operation | Command |
| --- | --- |
| Install | `npx skills add samber/cc-skills-golang --skill golang-security -y --copy` |
| Update | `npx skills update golang-security -p -y` |
| Restore from lock | `npx skills install --frozen-lockfile` |
| Catalog | `https://skills.sh/samber/cc-skills-golang` |

## 5. Isolated reproducibility

| Check | Result |
| --- | --- |
| Fresh empty git project + skills CLI install | **PASS** |
| `SKILL.md` byte hash vs pilot | **PASS** (identical) |
| Portable GitHub `skills-lock.json` produced | **PASS** |

## 6. Exact remediation plan (golang-core) — STOP for approval

Do **not** apply without separate user approval:

1. In golang-core working tree only, reinstall/normalize via official CLI so lock becomes GitHub-sourced, e.g.  
   `npx skills add samber/cc-skills-golang --skill golang-security -y --copy --force`  
   (or equivalent update/restore that rewrites lock without changing skill bytes if hash already matches).
2. Verify `skills-lock.json` `sourceType` is `github` and `source` is `samber/cc-skills-golang` (no `/tmp` path).
3. Verify `computedHash` unchanged (`050d0407…`) unless intentionally upgrading.
4. Optional policy step: copy upstream `LICENSE` into `.agents/skills/golang-security/LICENSE` if notice-file adjacency is required beyond frontmatter.
5. Commit on golang-core under that project’s own approval — **not** from this PSS release-readiness lượt.
6. Do not invent a custom installer or alternate lock schema.

## 7. Classification for acceptance matrix

| Item | Initial Audit (`5c1105c`) | Final UAT-05 Closure (`e98c9b7ac1f33b64f1c8e471a6746742443c443e`) |
| --- | --- | --- |
| Upstream MIT + copyright verified | **PASS** | **PASS** — verbatim `LICENSE` preserved at `.agents/licenses/golang-security.LICENSE` |
| Skill content reproducibility via skills CLI | **PASS** | **PASS** — all 14 upstream files byte-identical (`v1.2.2`, `computedHash: 050d0407…`) |
| Pilot lock portability | NOT VERIFIED / remediation pending | **PASS / RESOLVED** — GitHub-sourced (`samber/cc-skills-golang`), pinned commit `545e9d9aaf00df6a5ac8ff6c7bb3f977a6621bbf` |
| Upstream license preservation without hash drift | DEFERRED / CLI behavior | **PASS / RESOLVED** — `.agents/licenses/golang-security.LICENSE` outside hashed skill dir; CLI reports `"status": "tracked"` |

## 8. Closure (UAT-05) — golang-core Remediation Verified

Verified read-only against pilot repository `golang-core` (`master`, commit `e98c9b7ac1f33b64f1c8e471a6746742443c443e`, report `docs/project-skills-license-portability-remediation.md`, CLI `skills@1.10.1`):

| Criterion | Verified Result |
| --- | --- |
| Portable GitHub-sourced lockfile | **PASS** — `skills-lock.json` schema v2, `sourceType: "github"`, `source: "samber/cc-skills-golang"`, `skillPath: "skills/golang-security/SKILL.md"`; zero `/tmp` or local paths |
| Immutable upstream revision | **PASS** — `commit: "545e9d9aaf00df6a5ac8ff6c7bb3f977a6621bbf"` |
| Original skill content preserved | **PASS** — `golang-security` `metadata.version: "1.2.2"`, all 14 upstream files byte-identical, `computedHash: "050d04076da4c392e80620b26688de64aab74da46f486f1fc784fa8a2f3b0444"` |
| MIT license preserved | **PASS** — verbatim upstream MIT `LICENSE` (`Copyright (c) 2026 Samuel Berthe`, 1070 bytes, SHA-256 `a6735e3815503be2fc1ae4813758cb3d0c24a5309df508309ce180cf5a4ead58`) stored externally at `.agents/licenses/golang-security.LICENSE` |
| Clean CLI tracking status | **PASS** — `skills@1.10.1 list --json` reports `"status": "tracked"` (zero hash drift); `update --project -y` reports up to date; `install -a codex --frozen-lockfile --dry-run` exits `0` |
| Frozen-lockfile restoration | **PASS** — isolated full-repo checkout, deleting `.agents/skills/golang-security` and running `skills@1.10.1 install -a codex --frozen-lockfile` exits `0`, restores all 14 files byte-identically, leaves `skills-lock.json` byte-identical, and preserves `.agents/licenses/golang-security.LICENSE` untouched |
| No provider-specific copies or symlinks | **PASS** — `0` symlinks; zero tracked `.claude/`, `.cursor/`, `.kiro/`, `.codex/` files in commit `e98c9b7ac1f33b64f1c8e471a6746742443c443e` |

**Disposition:** Release gap `G21-LIC` **CLOSED / RESOLVED**. External license convention `.agents/licenses/<skill-name>.LICENSE` codified in PSS docs and `manage-project-skills`. Independent redistribution of `.agents/skills/<skill-name>/` outside the project must include `.agents/licenses/<skill-name>.LICENSE`.

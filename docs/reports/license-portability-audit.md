# License and Portability Audit — golang-security v1.2.2

**Kết luận** — Upstream MIT **PASS**. Installed skill body **reproducible** via official skills CLI. Pilot `skills-lock.json` currently embeds a **non-portable local temp source** → remediation on golang-core is required and **stopped for separate approval** (no golang-core writes in this lượt).  
**Ngày** — 2026-12-04 (Asia/Ho_Chi_Minh)  
**Baseline PSS** — `5c1105c`  
**Package** — `.agents/skills/golang-security` on golang-core · frontmatter version `1.2.2` · author `samber`

Evidence: [`docs/reports/evidence/license-portability/`](evidence/license-portability/)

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
      "source": "../../../../../tmp/[redacted-install]/repo",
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

| Item | Status |
| --- | --- |
| Upstream MIT + copyright verified | **PASS** |
| Skill content reproducibility via skills CLI | **PASS** |
| Pilot lock portability | **NOT VERIFIED / remediation pending** (proposed golang-core fix) |
| LICENSE file adjacent to installed skill | **DEFERRED / CLI behavior** — proposed limitation pending user acceptance |

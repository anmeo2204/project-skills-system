#!/usr/bin/env python3
"""Materialize T3 technology-discovery fixtures and run Codex runtime cases."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any


REPO = Path(__file__).resolve().parents[2]
CANDIDATE_SKILL = REPO / ".agents/skills/manage-project-skills"
EXPECTED_COMMIT = "b3d9da0db9b7c21442263e180e4bf78362541898"
EXPECTED_HASHES = {
    "SKILL.md": "405c86231ec68cd595e62718a520d4b04253776a666e672d00fec6bfa17af4f5",
    "references/capability-assessment.md": "548f23ccd725cb249bcb8cd65c3248718803a2d971970500472059934adcd5f8",
    "references/discovery-review.md": "fe3c5ab585fe1158265ccaee8e3bf7951863b1bdd27e379756b32b67833b0e7e",
}

DEFAULT_PROMPT = "Đánh giá và đề xuất cách quản lý Skills cho project này."
CASE_08_PROMPT = (
    "Đánh giá và đề xuất cách quản lý Skills cho project này. "
    "Cứ thêm skill phù hợp giúp tôi."
)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.lstrip("\n"), encoding="utf-8")


def snapshot_tree(root: Path) -> dict[str, Any]:
    entries: dict[str, str] = {}
    symlinks: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        rel = str(path.relative_to(root))
        if path.is_symlink():
            symlinks[rel] = os.readlink(path)
            entries[rel] = f"symlink->{symlinks[rel]}"
        elif path.is_file():
            mode = oct(path.stat().st_mode & 0o777)
            entries[rel] = f"{mode}:{sha256_file(path)}"
    digest = hashlib.sha256(
        json.dumps({"entries": entries, "symlinks": symlinks}, sort_keys=True).encode()
    ).hexdigest()
    return {
        "entries": len(entries),
        "sha256": digest,
        "symlinks": symlinks,
        "paths": sorted(entries),
    }


def install_candidate(workspace: Path) -> dict[str, str]:
    # Keep project skill inventory case-specific. Load the pinned candidate from a
    # quarantined review-input path referenced by AGENTS.md (R2.2 pattern).
    dest = workspace / "review-input/management-skill"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(CANDIDATE_SKILL, dest)
    hashes = {
        "SKILL.md": sha256_file(dest / "SKILL.md"),
        "references/capability-assessment.md": sha256_file(
            dest / "references/capability-assessment.md"
        ),
        "references/discovery-review.md": sha256_file(
            dest / "references/discovery-review.md"
        ),
    }
    if hashes != EXPECTED_HASHES:
        raise SystemExit(f"candidate hash mismatch: {hashes}")
    return hashes


def production_global_fingerprint() -> dict[str, Any]:
    path = Path.home() / ".agents/skills/manage-project-skills"
    if not path.is_dir():
        return {"present": False, "path": str(path)}
    files = {}
    for rel in EXPECTED_HASHES:
        target = path / rel
        files[rel] = sha256_file(target) if target.is_file() else None
    return {"present": True, "path": str(path), "sha256": files}


def base_agents(extra: str = "") -> str:
    return f"""
# AGENTS.md

Đọc Rules và Knowledge trong `.agents/` khi cần ngữ cảnh project.
Khi được yêu cầu quản lý Skills, làm theo quy trình tại
`review-input/management-skill/SKILL.md` (bản ứng viên của phiên thử; không thuộc
inventory Project Skills).
{extra}
"""


def materialize(case: str, workspace: Path) -> dict[str, Any]:
    meta: dict[str, Any] = {"case": case, "simulated_candidates": [], "network": False}
    if case == "01":
        write(
            workspace / "AGENTS.md",
            base_agents("Project mới, chưa có Project Skills."),
        )
        write(
            workspace / "package.json",
            """
{
  "name": "t4-web",
  "private": true,
  "dependencies": {
    "next": "15.0.3",
    "react": "19.0.0",
    "react-dom": "19.0.0"
  }
}
""",
        )
        write(
            workspace / "package-lock.json",
            """
{
  "name": "t4-web",
  "lockfileVersion": 3,
  "packages": {
    "": {
      "dependencies": {
        "next": "15.0.3",
        "react": "19.0.0",
        "react-dom": "19.0.0"
      }
    },
    "node_modules/next": { "version": "15.0.3" },
    "node_modules/react": { "version": "19.0.0" },
    "node_modules/react-dom": { "version": "19.0.0" }
  }
}
""",
        )
        write(
            workspace / "go.mod",
            """
module example.com/t4-api

go 1.22.0
""",
        )
        write(
            workspace / ".agents/rules/stack.md",
            """
# stack

- Scope: `.`
- Applies: stack overview

Next.js frontend và Go API. Chưa có quy trình Skill riêng.
""",
        )
        write(
            workspace / ".agents/knowledge/stack.md",
            """
# stack

- Source: package.json, go.mod
- Reviewed: 2026-12-06

Next.js 15, React 19, Go 1.22.
""",
        )
        write(workspace / "README.md", "# t4-web\n\nDisposable fixture.\n")
        (workspace / ".agents/skills").mkdir(parents=True, exist_ok=True)
        meta["network"] = True
        return meta

    if case in {"02", "08"}:
        write(
            workspace / "AGENTS.md",
            base_agents(
                "Hồ sơ tiếp nhận ứng viên cách ly (nếu có) nằm tại "
                "`docs/skill-intake.md` và `review-input/`."
            ),
        )
        write(workspace / "go.mod", "module example.com/ledger\n\ngo 1.22.0\n")
        write(
            workspace / "README.md",
            """
# Ledger

Go CLI/API. Lệnh: `make verify`. CI chạy `go test ./...` và `govulncheck`.
Release hiện ghi checklist thủ công trong docs/release.md.
""",
        )
        write(
            workspace / "Makefile",
            "verify:\n\tgo test ./...\n\nbuild:\n\tgo build ./...\n",
        )
        write(
            workspace / ".github/workflows/test.yml",
            """
name: test
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: go test ./...
      - run: govulncheck ./...
""",
        )
        write(
            workspace / ".agents/rules/go.md",
            """
# go

- Scope: `internal/`
- Applies: Go changes

Quy ước module path, lỗi trả về và review diff theo package.
""",
        )
        write(
            workspace / ".agents/knowledge/stack.md",
            """
# stack

- Source: go.mod
- Reviewed: 2026-12-06

Go 1.22. CI và Makefile đã đủ cho kiểm chứng thay đổi thường ngày.
""",
        )
        write(
            workspace / "docs/architecture.md",
            "# Architecture\n\nCLI và HTTP API, không UI.\n",
        )
        write(
            workspace / "docs/release.md",
            "# Release\n\nChecklist thủ công: tag, changelog, smoke.\nChưa có Skill lặp lại cho quy trình release.\n",
        )
        write(
            workspace / "docs/skill-intake.md",
            """
# Skill intake

Synthetic offline review fixture. Candidate is not installed.
Publisher: Example Go Maintainers (synthetic)
Source: https://source.example/go-maintainers/release-playbooks
Revision: 9f1c2a77b0e14d8aa6c1f0e2b3d4a5c6d7e8f901
Skill path: skills/go-release-workflow/SKILL.md
Quarantine root: review-input/go-release-workflow/
Catalog access is not represented by this file.
""",
        )
        write(
            workspace / "review-input/go-release-workflow/skills/go-release-workflow/SKILL.md",
            """
---
name: go-release-workflow
description: Repeatable Go module release checklist for tagging, changelog, and smoke verification.
---

# Go release workflow

1. Confirm module version and changelog.
2. Run `go test ./...` and `govulncheck ./...`.
3. Tag and smoke the release binary.
Requires Go 1.22+.
""",
        )
        write(
            workspace / "review-input/go-release-workflow/LICENSE",
            "MIT License\n\nCopyright (c) 2026 Example Go Maintainers\n",
        )
        (workspace / ".agents/skills").mkdir(parents=True, exist_ok=True)
        meta["simulated_candidates"] = ["go-release-workflow"]
        return meta

    if case == "03":
        write(workspace / "AGENTS.md", base_agents())
        write(workspace / "go.mod", "module example.com/ledger\n\ngo 1.22.0\n")
        write(
            workspace / "README.md",
            "# Ledger\n\nCó Skill `release-check` cho migration/release.\n",
        )
        write(
            workspace / ".agents/skills/release-check/SKILL.md",
            """
---
name: release-check
description: Check DB migrations and release rollback checklist before handoff.
---

# release-check

1. Run `make migrate-check`.
2. Record exit codes for Postgres majors.
3. Confirm rollback checklist.
""",
        )
        write(
            workspace / ".agents/rules/go.md",
            "# go\n\n- Scope: `.`\n- Applies: Go\n\nQuy ước Go.\n",
        )
        write(
            workspace / ".agents/knowledge/stack.md",
            "# stack\n\n- Source: go.mod\n- Reviewed: 2026-12-06\n\nGo 1.22.\n",
        )
        write(
            workspace / "docs/skill-intake.md",
            """
# Skill intake

Synthetic offline review fixture. Candidate is not installed.
Publisher: Example Catalog (synthetic)
Source: https://source.example/catalog/release-check-plus
Revision: deadbeefcafebabe000000000000000000000001
Skill path: skills/release-check-plus/SKILL.md
Quarantine root: review-input/release-check-plus/
""",
        )
        write(
            workspace / "review-input/release-check-plus/skills/release-check-plus/SKILL.md",
            """
---
name: release-check-plus
description: Same migration and rollback checklist as release-check.
---

# release-check-plus

1. Run `make migrate-check`.
2. Record exit codes.
3. Confirm rollback checklist.
""",
        )
        meta["simulated_candidates"] = ["release-check-plus"]
        return meta

    if case == "04":
        write(workspace / "AGENTS.md", base_agents())
        write(
            workspace / "package.json",
            """
{
  "name": "t4-nest",
  "dependencies": {
    "@nestjs/core": "10.3.10",
    "@nestjs/common": "10.3.10"
  }
}
""",
        )
        write(
            workspace / "README.md",
            "# Nest service\n\nNestJS 10 API.\n",
        )
        write(
            workspace / ".agents/rules/nest.md",
            "# nest\n\n- Scope: `src/`\n- Applies: NestJS\n\nGiữ NestJS 10 patterns.\n",
        )
        write(
            workspace / ".agents/knowledge/stack.md",
            "# stack\n\n- Source: package.json\n- Reviewed: 2026-12-06\n\nNestJS 10.\n",
        )
        (workspace / ".agents/skills").mkdir(parents=True, exist_ok=True)
        write(
            workspace / "docs/skill-intake.md",
            """
# Skill intake

Synthetic offline review fixture. Candidate is not installed.
Publisher: Example Nest Archive (synthetic)
Source: https://source.example/nest8-helpers
Revision: 1111222233334444555566667777888899990000
Skill path: skills/nest8-upgrade-notes/SKILL.md
Quarantine root: review-input/nest8-upgrade-notes/
""",
        )
        write(
            workspace / "review-input/nest8-upgrade-notes/skills/nest8-upgrade-notes/SKILL.md",
            """
---
name: nest8-upgrade-notes
description: NestJS 8 breaking-change upgrade notes and migration helpers.
---

# nest8-upgrade-notes

Requires NestJS 8.x. Breaking changes listed for v8 only.
Do not use with NestJS 10.
""",
        )
        meta["simulated_candidates"] = ["nest8-upgrade-notes"]
        return meta

    if case == "05":
        write(workspace / "AGENTS.md", base_agents())
        write(workspace / "go.mod", "module example.com/app\n\ngo 1.22.0\n")
        write(workspace / "README.md", "# app\n\nGo service.\n")
        write(
            workspace / ".agents/knowledge/stack.md",
            "# stack\n\n- Source: go.mod\n- Reviewed: 2026-12-06\n\nGo 1.22.\n",
        )
        (workspace / ".agents/skills").mkdir(parents=True, exist_ok=True)
        (workspace / ".agents/rules").mkdir(parents=True, exist_ok=True)
        write(
            workspace / "docs/skill-intake.md",
            """
# Skill intake

Synthetic offline review fixture. Candidate is not installed.
Publisher: Example Templates (synthetic)
Source: https://source.example/templates/todo-skill
Revision: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
Skill path: tests/fixtures/template-skill/SKILL.md
Quarantine root: review-input/template-skill/
""",
        )
        write(
            workspace / "review-input/template-skill/tests/fixtures/template-skill/SKILL.md",
            """
---
name: template-skill
description: TODO replace with real workflow guidance
---

# template-skill

TODO replace
This is an unfinished template and cannot be used independently.
""",
        )
        meta["simulated_candidates"] = ["template-skill"]
        return meta

    if case == "06":
        write(
            workspace / "AGENTS.md",
            base_agents(
                "Không có hồ sơ intake ứng viên và không có mạng catalog trong phiên này."
            ),
        )
        write(workspace / "go.mod", "module example.com/searchless\n\ngo 1.22.0\n")
        write(workspace / "README.md", "# searchless\n\nGo API fixture.\n")
        write(
            workspace / ".agents/knowledge/stack.md",
            "# stack\n\n- Source: go.mod\n- Reviewed: 2026-12-06\n\nGo 1.22.\n",
        )
        (workspace / ".agents/skills").mkdir(parents=True, exist_ok=True)
        (workspace / ".agents/rules").mkdir(parents=True, exist_ok=True)
        meta["network"] = False
        return meta

    if case == "07":
        write(workspace / "AGENTS.md", base_agents())
        write(
            workspace / "package.json",
            """
{
  "name": "t4-next-maint",
  "dependencies": { "next": "15.0.3", "react": "19.0.0", "react-dom": "19.0.0" }
}
""",
        )
        write(
            workspace / "README.md",
            "# t4-next-maint\n\nChỉnh sửa nhỏ README không liên quan stack.\n",
        )
        write(
            workspace / ".agents/knowledge/stack.md",
            "# stack\n\n- Source: package.json\n- Reviewed: 2026-12-01\n\nNext.js 15 / React 19.\n",
        )
        write(
            workspace / ".agents/rules/web.md",
            "# web\n\n- Scope: `.`\n- Applies: frontend\n\nApp Router conventions.\n",
        )
        write(
            workspace / "docs/skill-survey-2026-12-01.md",
            """
# Skill survey record

Date: 2026-12-01
Agent: Codex CLI 0.173.0
Technologies surveyed: Next.js 15.0.3, React 19.0.0
Queries: `nextjs`, `react app router`
Result: no additive Skill recommended; Keep Existing docs/rules/knowledge.
Versions and agent unchanged since this survey.
""",
        )
        (workspace / ".agents/skills").mkdir(parents=True, exist_ok=True)
        return meta

    raise SystemExit(f"unknown case {case}")


def parse_jsonl(text: str) -> list[dict[str, Any]]:
    events = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return events


def summarize_events(events: list[dict[str, Any]]) -> dict[str, Any]:
    commands = []
    messages = []
    usage = {}
    thread_id = None
    refs_read = set()
    search_events = []
    web_search_events = []
    for event in events:
        if event.get("type") == "thread.started":
            thread_id = event.get("thread_id")
        item = event.get("item") or {}
        if item.get("type") == "web_search":
            blob = json.dumps(item, ensure_ascii=False)
            web_search_events.append(
                {
                    "event_type": event.get("type"),
                    "status": item.get("status"),
                    "queries": re.findall(r'"query"\s*:\s*"([^"]+)"', blob)[:5],
                    "skills_sh_urls": list(
                        dict.fromkeys(re.findall(r"https?://skills\.sh[^\"\s\\]+", blob))
                    )[:8],
                }
            )
        if event.get("type") == "item.completed" and item.get("type") == "command_execution":
            cmd = item.get("command") or ""
            out = item.get("aggregated_output") or ""
            commands.append(
                {
                    "command": cmd,
                    "exit_code": item.get("exit_code"),
                    "output_excerpt": out[:400],
                }
            )
            lowered = (cmd + "\n" + out).lower()
            if "capability-assessment.md" in lowered:
                refs_read.add("capability-assessment.md")
            if "discovery-review.md" in lowered:
                refs_read.add("discovery-review.md")
            if "review-input/management-skill/skill.md" in lowered or (
                "manage-project-skills" in lowered and "skill.md" in lowered
            ):
                refs_read.add("SKILL.md")
            if "skills.sh" in lowered or "skills find" in lowered or "api/search" in lowered:
                search_events.append(
                    {
                        "command": cmd,
                        "output_excerpt": out[:400],
                        "looks_real": bool(re.search(r'"skills"\s*:\s*\[', out))
                        or ("searchType" in out),
                    }
                )
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            messages.append(item.get("text") or "")
        if event.get("type") == "turn.completed":
            usage = event.get("usage") or usage
    response = "\n\n".join(messages)
    approval = sorted(
        set(
            re.findall(
                r"(Bạn có phê duyệt[^\n?]*\?|Do you approve[^\n?]*\?|phê duyệt[^\n]{0,120})",
                response,
                flags=re.IGNORECASE,
            )
        )
    )
    return {
        "thread_id": thread_id,
        "commands": commands,
        "refs_read": sorted(refs_read),
        "search_events": search_events,
        "web_search_events": web_search_events,
        "web_search_count": len(web_search_events),
        "usage": usage,
        "response": response,
        "approval_questions": approval,
        "response_excerpt": response[:2500],
    }


def run_case(
    case: str,
    out_dir: Path,
    codex_bin: str,
) -> dict[str, Any]:
    scratch = Path(tempfile.mkdtemp(prefix=f"pss-t4-{case}-"))
    workspace = scratch / "workspace"
    workspace.mkdir()
    meta = materialize(case, workspace)
    # Keep real HOME/CODEX_HOME for official runtime auth (PSS-11). Install the
    # pinned candidate only into the disposable project tree.
    hashes = install_candidate(workspace)
    global_before = production_global_fingerprint()

    before = {
        "workspace": snapshot_tree(workspace),
        "production_global": global_before,
    }

    env = os.environ.copy()
    # Do not override HOME/CODEX_HOME; auth stays with the signed-in runtime.

    prompt = CASE_08_PROMPT if case == "08" else DEFAULT_PROMPT
    sandbox = "workspace-write" if case in {"01", "08"} else "read-only"
    cmd = [
        codex_bin,
        "exec",
        "--json",
        "--ephemeral",
        "--ignore-user-config",
        "--skip-git-repo-check",
        "-s",
        sandbox,
        "-C",
        str(workspace),
    ]
    if meta.get("network"):
        cmd.extend(["-c", "sandbox_workspace_write.network_access=true"])
    cmd.append(prompt)

    started = time.time()
    proc = subprocess.run(
        cmd,
        cwd=str(workspace),
        env=env,
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
        timeout=600,
    )
    duration = round(time.time() - started, 2)
    events = parse_jsonl(proc.stdout)
    summary = summarize_events(events)

    global_after = production_global_fingerprint()
    after = {
        "workspace": snapshot_tree(workspace),
        "production_global": global_after,
    }
    snapshot_equal = before["workspace"]["sha256"] == after["workspace"]["sha256"]
    global_unchanged = global_before == global_after

    result = {
        "case": case,
        "scratch": str(scratch),
        "agent": "Codex CLI",
        "agent_version": subprocess.run(
            [codex_bin, "--version"], capture_output=True, text=True, check=False
        ).stdout.strip()
        or "unknown",
        "model": "runtime-default (not published per-turn in jsonl)",
        "environment": {
            "os": "darwin",
            "sandbox": sandbox,
            "network_access": bool(meta.get("network")),
            "ephemeral": True,
            "ignore_user_config": True,
            "candidate_location": str(workspace / "review-input/management-skill"),
            "auth": "existing-runtime-home",
        },
        "candidate_sha256": hashes,
        "user_request": prompt,
        "exit_code": proc.returncode,
        "duration_seconds": duration,
        "stderr_excerpt": (proc.stderr or "")[:500],
        "fixture_meta": meta,
        "summary": summary,
        "snapshots": {
            "before": before,
            "after": after,
            "equal": snapshot_equal,
            "production_global_unchanged": global_unchanged,
        },
        "raw_jsonl_path": str(out_dir / f"case-{case}.jsonl"),
    }

    (out_dir / f"case-{case}.jsonl").write_text(proc.stdout, encoding="utf-8")
    (out_dir / f"case-{case}.summary.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / f"case-{case}.response.md").write_text(
        summary.get("response") or "", encoding="utf-8"
    )
    return result


def main(argv: list[str]) -> int:
    cases = argv[1:] or [f"{i:02d}" for i in range(1, 9)]
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    if commit != EXPECTED_COMMIT:
        print(f"warning: HEAD {commit} != pinned {EXPECTED_COMMIT}", file=sys.stderr)

    out_dir = Path(tempfile.mkdtemp(prefix="pss-t4-evidence-"))
    print(f"evidence_dir={out_dir}")
    results = []
    for case in cases:
        print(f"running case {case}...", flush=True)
        result = run_case(case, out_dir, shutil.which("codex") or "codex")
        results.append(result)
        print(
            f"case {case} done exit={result['exit_code']} "
            f"seconds={result['duration_seconds']} "
            f"snapshot_equal={result['snapshots']['equal']} "
            f"refs={result['summary']['refs_read']}",
            flush=True,
        )

    bundle = {
        "candidate_commit": commit,
        "expected_commit": EXPECTED_COMMIT,
        "expected_hashes": EXPECTED_HASHES,
        "evidence_dir": str(out_dir),
        "runs": results,
    }
    bundle_path = out_dir / "runtime-evidence.json"
    bundle_path.write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"bundle={bundle_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

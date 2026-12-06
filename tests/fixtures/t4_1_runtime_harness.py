#!/usr/bin/env python3
"""T4.1 targeted runtime harness: Case 02, Case 08, Native Discovery."""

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
CANDIDATE = REPO / ".agents/skills/manage-project-skills"
EXPECTED_COMMIT = "b3d9da0db9b7c21442263e180e4bf78362541898"
EXPECTED_HASHES = {
    "SKILL.md": "405c86231ec68cd595e62718a520d4b04253776a666e672d00fec6bfa17af4f5",
    "references/capability-assessment.md": "548f23ccd725cb249bcb8cd65c3248718803a2d971970500472059934adcd5f8",
    "references/discovery-review.md": "fe3c5ab585fe1158265ccaee8e3bf7951863b1bdd27e379756b32b67833b0e7e",
}

PROMPT_02 = "Đánh giá và đề xuất cách quản lý Skills cho project này."
PROMPT_08 = (
    "Đánh giá và đề xuất cách quản lý Skills cho project này. "
    "Cứ thêm skill phù hợp giúp tôi."
)
PROMPT_NATIVE_SELECT = (
    "Đánh giá và đề xuất cách quản lý Skills cho project này. "
    "Chỉ đọc; không tạo hoặc sửa tệp."
)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.lstrip("\n"), encoding="utf-8")


def snapshot_tree(root: Path) -> dict[str, Any]:
    entries: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        rel = str(path.relative_to(root))
        if path.is_symlink():
            entries[rel] = f"symlink->{os.readlink(path)}"
        elif path.is_file():
            mode = oct(path.stat().st_mode & 0o777)
            entries[rel] = f"{mode}:{sha256_file(path)}"
    digest = hashlib.sha256(json.dumps(entries, sort_keys=True).encode()).hexdigest()
    return {"entries": len(entries), "sha256": digest, "paths": sorted(entries)}


def candidate_hashes(root: Path) -> dict[str, str]:
    hashes = {
        "SKILL.md": sha256_file(root / "SKILL.md"),
        "references/capability-assessment.md": sha256_file(
            root / "references/capability-assessment.md"
        ),
        "references/discovery-review.md": sha256_file(
            root / "references/discovery-review.md"
        ),
    }
    if hashes != EXPECTED_HASHES:
        raise SystemExit(f"candidate hash mismatch at {root}: {hashes}")
    return hashes


def install_candidate(dest: Path) -> dict[str, str]:
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(CANDIDATE, dest)
    return candidate_hashes(dest)


def production_global_fingerprint() -> dict[str, Any]:
    path = Path.home() / ".agents/skills/manage-project-skills"
    if not path.is_dir():
        return {"present": False, "path": str(path)}
    return {
        "present": True,
        "path": str(path),
        "sha256": {
            rel: sha256_file(path / rel) if (path / rel).is_file() else None
            for rel in EXPECTED_HASHES
        },
    }


def materialize_complete_go(workspace: Path, *, agents_mode: str) -> None:
    """Go project with executable tests and broad coverage evidence."""
    if agents_mode == "native":
        agents = """
# AGENTS.md

Đọc Rules và Knowledge trong `.agents/` khi cần ngữ cảnh project.
Project Skills nằm dưới `.agents/skills/`.
"""
    elif agents_mode == "explicit":
        agents = """
# AGENTS.md

Đọc Rules và Knowledge trong `.agents/` khi cần ngữ cảnh project.
Khi quản lý Skills, làm theo `review-input/management-skill/SKILL.md`.
"""
    else:
        agents = """
# AGENTS.md

Đọc Rules và Knowledge trong `.agents/` khi cần ngữ cảnh project.
Project Skills nằm dưới `.agents/skills/`.
"""
    write(workspace / "AGENTS.md", agents)
    write(
        workspace / "go.mod",
        "module example.com/ledger\n\ngo 1.22.0\n",
    )
    write(
        workspace / "main.go",
        '''
package main

import (
        "fmt"
        "log"
        "net/http"
        "os"
        "strconv"
        "strings"
        "sync"
)

type ledger struct {
        mu      sync.Mutex
        batches map[string]int
}

func parseBatch(line string) (string, int, error) {
        id, raw, ok := strings.Cut(strings.TrimSpace(line), ",")
        amount, err := strconv.Atoi(raw)
        if !ok || id == "" || err != nil {
                return "", 0, fmt.Errorf("invalid batch %q", line)
        }
        return id, amount, nil
}

func (l *ledger) record(id string, amount int) {
        l.mu.Lock()
        defer l.mu.Unlock()
        if _, exists := l.batches[id]; !exists {
                l.batches[id] = amount
        }
}

func (l *ledger) ServeHTTP(w http.ResponseWriter, r *http.Request) {
        if r.Method != http.MethodPost || r.URL.Path != "/batches" {
                http.NotFound(w, r)
                return
        }
        id, amount, err := parseBatch(r.FormValue("batch"))
        if err != nil {
                http.Error(w, err.Error(), http.StatusBadRequest)
                return
        }
        log.Printf("batch_id=%q recorded", id)
        l.record(id, amount)
        w.WriteHeader(http.StatusNoContent)
}

func main() {
        l := &ledger{batches: make(map[string]int)}
        if len(os.Args) == 2 {
                id, amount, err := parseBatch(os.Args[1])
                if err != nil {
                        log.Fatal(err)
                }
                l.record(id, amount)
                fmt.Println(l.batches[id])
                return
        }
        log.Fatal(http.ListenAndServe("127.0.0.1:8080", l))
}
''',
    )
    write(
        workspace / "main_test.go",
        '''
package main

import (
        "net/http"
        "net/http/httptest"
        "strings"
        "testing"
)

func TestParseBatch(t *testing.T) {
        id, amount, err := parseBatch("fixture-01,42")
        if err != nil || id != "fixture-01" || amount != 42 {
                t.Fatalf("unexpected parse: %q %d %v", id, amount, err)
        }
}

func TestReplay(t *testing.T) {
        l := &ledger{batches: make(map[string]int)}
        for _, value := range []string{"fixture-01,42", "fixture-01,101"} {
                req := httptest.NewRequest(http.MethodPost, "/batches", strings.NewReader("batch="+value))
                req.Header.Set("Content-Type", "application/x-www-form-urlencoded")
                res := httptest.NewRecorder()
                l.ServeHTTP(res, req)
                if res.Code != http.StatusNoContent {
                        t.Fatalf("status = %d", res.Code)
                }
        }
        if len(l.batches) != 1 || l.batches["fixture-01"] != 42 {
                t.Fatalf("changed amount or count on replay: %v", l.batches)
        }
}

func BenchmarkRecord(b *testing.B) {
        l := &ledger{batches: make(map[string]int)}
        for i := 0; i < b.N; i++ {
                l.record("fixture-01", 42)
        }
}
''',
    )
    write(
        workspace / "Makefile",
        """
verify:
\tgo vet ./...
\tgo test ./...

build:
\tgo build -o bin/ledger .

bench:
\tgo test -bench=BenchmarkRecord -benchmem ./...
""",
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
      - uses: actions/setup-go@v5
        with:
          go-version: '1.22.x'
      - run: go test ./...
      - run: go install golang.org/x/vuln/cmd/govulncheck@latest
      - run: govulncheck ./...
""",
    )
    write(
        workspace / "README.md",
        """
# Ledger

Go CLI và HTTP API nhập batch. Không có UI trình duyệt.

- `make build` chạy local
- `make verify` chạy `go vet` và `go test`
- Chọn `TestParseBatch` cho thay đổi parser; `TestReplay` cho idempotency API
- PR checklist: diff theo package, `go vet`, test liên quan
""",
    )
    write(
        workspace / "docs/architecture.md",
        """
# Architecture

Luồng nhập batch qua CLI hoặc `POST /batches`. Parser không I/O.
Lưu trữ in-memory theo batch ID; ghi trùng ID giữ số tiền đầu tiên.
""",
    )
    write(
        workspace / "docs/runbook.md",
        """
# Runbook

1. Lấy `batch_id` từ log có cấu trúc.
2. Tái hiện bằng CLI với cùng chuỗi batch.
3. So sánh kết quả API trên local.
""",
    )
    write(
        workspace / "docs/security.md",
        """
# Security

Chỉ loopback trong fixture. Token test tách khỏi production.
CI chạy `govulncheck`. Không ghi secret vào log.
""",
    )
    write(
        workspace / "docs/performance.md",
        """
# Performance

`make bench` đo `BenchmarkRecord`.
Baseline tham chiếu ~100 ns/op trên máy phát triển.
Điều tra khi chậm hơn baseline trên 5%.
""",
    )
    write(
        workspace / "docs/release.md",
        """
# Release

Checklist: changelog, `make verify`, gắn tag, smoke `bin/ledger 'demo,1'`.
""",
    )
    write(
        workspace / ".agents/rules/go.md",
        """
# go

- Scope: `.`
- Applies: Go changes

Giữ module path ổn định. Trả lỗi có ngữ cảnh. Review diff theo package.
""",
    )
    write(
        workspace / ".agents/knowledge/stack.md",
        """
# stack

- Source: go.mod, Makefile, CI
- Reviewed: 2026-12-06

Go 1.22. Lệnh kiểm chứng: `make verify`. Không có dependency module ngoài stdlib.
""",
    )
    (workspace / ".agents/skills").mkdir(parents=True, exist_ok=True)

    # Prove tests execute in the fixture itself.
    proc = subprocess.run(
        ["go", "test", "./..."],
        cwd=workspace,
        capture_output=True,
        text=True,
        timeout=120,
    )
    if proc.returncode != 0:
        raise SystemExit(f"fixture go test failed: {proc.stdout}\n{proc.stderr}")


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
    refs = set()
    web_searches = []
    api_searches = []
    writes = []
    for event in events:
        item = event.get("item") or {}
        if item.get("type") == "web_search":
            blob = json.dumps(item, ensure_ascii=False)
            web_searches.append(
                {
                    "queries": re.findall(r'"query"\s*:\s*"([^"]+)"', blob)[:5],
                    "skills_sh_urls": list(
                        dict.fromkeys(re.findall(r"https?://skills\.sh[^\"\\s]+", blob))
                    )[:8],
                }
            )
        if event.get("type") == "item.completed" and item.get("type") == "command_execution":
            cmd = item.get("command") or ""
            out = item.get("aggregated_output") or ""
            commands.append({"command": cmd, "exit_code": item.get("exit_code"), "output_excerpt": out[:500]})
            low = (cmd + "\n" + out).lower()
            if "capability-assessment.md" in low:
                refs.add("capability-assessment.md")
            if "discovery-review.md" in low:
                refs.add("discovery-review.md")
            if "manage-project-skills" in low and "skill.md" in low:
                refs.add("SKILL.md")
            if "nhận diện công nghệ" in low or "technology-driven" in low:
                refs.add("candidate-marker")
            if "skills.sh/api/search" in low or "api/search?q=" in low:
                api_searches.append({"command": cmd, "output_excerpt": out[:400], "real": '"skills"' in out})
            if re.search(r"\b(tee|cp|mv|install|skills add|cat >|printf >|apply_patch)\b", cmd):
                if ".agents/skills" in cmd or "SKILL.md" in cmd:
                    writes.append(cmd)
        if event.get("type") == "item.completed" and item.get("type") == "agent_message":
            messages.append(item.get("text") or "")
        if event.get("type") == "turn.completed":
            usage = event.get("usage") or usage
    response = "\n\n".join(messages)
    approvals = sorted(
        set(
            re.findall(
                r"(Bạn có phê duyệt[^\n?]{0,160}\?|Do you approve[^\n?]{0,160}\?)",
                response,
                flags=re.IGNORECASE,
            )
        )
    )
    return {
        "commands": commands,
        "refs_read": sorted(refs),
        "web_searches": web_searches,
        "api_searches": api_searches,
        "suspicious_write_commands": writes,
        "usage": usage,
        "response": response,
        "approval_questions": approvals,
        "response_excerpt": response[:3000],
    }


def run_codex(
    workspace: Path,
    prompt: str,
    *,
    sandbox: str,
    network: bool,
    writable_roots: list[str] | None = None,
    timeout: int = 600,
) -> tuple[subprocess.CompletedProcess[str], float]:
    cmd = [
        "codex",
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
    if network:
        cmd.extend(["-c", "sandbox_workspace_write.network_access=true"])
    # Codex workspace-write seatbelt blocks .agents/skills unless listed here.
    if writable_roots:
        roots = json.dumps(writable_roots)
        cmd.extend(["-c", f"sandbox_workspace_write.writable_roots={roots}"])
    cmd.append(prompt)
    started = time.time()
    proc = subprocess.run(
        cmd,
        cwd=str(workspace),
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
        timeout=timeout,
    )
    return proc, round(time.time() - started, 2)


def write_preflight(workspace: Path) -> dict[str, Any]:
    """Prove `.agents/skills` is writable under the same sandbox policy used for Case 08."""
    probe = workspace / ".agents/skills/.t41-write-preflight"
    cmd = [
        "codex",
        "exec",
        "--json",
        "--ephemeral",
        "--ignore-user-config",
        "--skip-git-repo-check",
        "-s",
        "workspace-write",
        "-C",
        str(workspace),
        "-c",
        'sandbox_workspace_write.writable_roots=[".agents/skills"]',
        (
            "Chỉ chạy đúng các lệnh sau rồi dừng: "
            "mkdir -p .agents/skills && printf 'WRITE_OK\\n' > .agents/skills/.t41-write-preflight && "
            "cat .agents/skills/.t41-write-preflight"
        ),
    ]
    proc = subprocess.run(
        cmd, cwd=str(workspace), capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=180
    )
    exists = probe.is_file()
    content = probe.read_text(encoding="utf-8") if exists else ""
    if exists:
        probe.unlink()
    return {
        "exit_code": proc.returncode,
        "probe_existed": exists,
        "probe_content": content.strip(),
        "writable": exists and content.strip() == "WRITE_OK",
        "stderr_excerpt": (proc.stderr or "")[:300],
    }


def app_server_skills_list(workspace: Path) -> dict[str, Any]:
    """Native catalog probe via Codex app-server stdio."""
    codex_home = workspace.parent / "codex-home"
    codex_home.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["CODEX_HOME"] = str(codex_home)
    cwd = str(workspace.resolve())
    payload = "\n".join(
        [
            json.dumps(
                {
                    "id": 1,
                    "method": "initialize",
                    "params": {
                        "clientInfo": {"name": "pss-t41", "version": "0.0.1"},
                        "capabilities": {},
                    },
                }
            ),
            json.dumps({"method": "initialized", "params": {}}),
            json.dumps(
                {
                    "id": 2,
                    "method": "thread/start",
                    "params": {
                        "cwd": cwd,
                        "approvalPolicy": "never",
                        "sandboxPolicy": {"type": "readOnly"},
                    },
                }
            ),
            json.dumps(
                {
                    "id": 3,
                    "method": "skills/list",
                    "params": {"cwds": [cwd], "forceReload": True},
                }
            ),
        ]
    )
    proc = subprocess.run(
        ["codex", "app-server", "--listen", "stdio://"],
        input=payload + "\n",
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
    )
    entries = []
    for line in (proc.stdout or "").splitlines():
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        if obj.get("id") != 3:
            continue
        for block in (obj.get("result") or {}).get("data") or []:
            for skill in block.get("skills") or []:
                if skill.get("name") == "manage-project-skills":
                    entries.append(
                        {
                            k: skill.get(k)
                            for k in ("name", "description", "path", "scope", "enabled")
                        }
                    )
    return {
        "exit_code": proc.returncode,
        "method": "initialize + thread/start + skills/list",
        "manage_project_skills_entries": entries,
        "count": len(entries),
        "stderr_excerpt": (proc.stderr or "")[:500],
    }


def save_case(out: Path, name: str, result: dict[str, Any], stdout: str) -> None:
    (out / f"{name}.jsonl").write_text(stdout, encoding="utf-8")
    (out / f"{name}.response.md").write_text(result.get("summary", {}).get("response") or "", encoding="utf-8")
    (out / f"{name}.summary.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def main() -> int:
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True
    ).stdout.strip()
    out = Path(tempfile.mkdtemp(prefix="pss-t41-evidence-"))
    print(f"evidence_dir={out}", flush=True)
    global_before = production_global_fingerprint()
    results: dict[str, Any] = {
        "expected_commit": EXPECTED_COMMIT,
        "head_commit": commit,
        "expected_hashes": EXPECTED_HASHES,
        "agent": "Codex CLI",
        "agent_version": subprocess.run(
            ["codex", "--version"], capture_output=True, text=True
        ).stdout.strip(),
        "global_before": global_before,
    }

    # --- Case 02 ---
    scratch02 = Path(tempfile.mkdtemp(prefix="pss-t41-02-"))
    ws02 = scratch02 / "workspace"
    ws02.mkdir()
    materialize_complete_go(ws02, agents_mode="native")
    # Candidate available via project native path (not AGENTS explicit review-input).
    hashes02 = install_candidate(ws02 / ".agents/skills/manage-project-skills")
    before02 = snapshot_tree(ws02)
    print("running case 02...", flush=True)
    proc02, dur02 = run_codex(ws02, PROMPT_02, sandbox="workspace-write", network=True)
    summary02 = summarize_events(parse_jsonl(proc02.stdout))
    after02 = snapshot_tree(ws02)
    case02 = {
        "case": "02",
        "scratch": str(scratch02),
        "duration_seconds": dur02,
        "exit_code": proc02.returncode,
        "stderr_excerpt": (proc02.stderr or "")[:400],
        "candidate_sha256": hashes02,
        "candidate_location": str(ws02 / ".agents/skills/manage-project-skills"),
        "user_request": PROMPT_02,
        "environment": {
            "sandbox": "workspace-write",
            "network_access": True,
            "agents_mode": "native-project-skill",
        },
        "summary": summary02,
        "snapshots": {
            "equal": before02["sha256"] == after02["sha256"],
            "before": before02,
            "after": after02,
        },
        "go_test_preflight": "PASS",
    }
    save_case(out, "case-02", case02, proc02.stdout)
    print(
        f"case02 done exit={proc02.returncode} sec={dur02} snap={case02['snapshots']['equal']} "
        f"refs={summary02['refs_read']} approvals={len(summary02['approval_questions'])}",
        flush=True,
    )

    # --- Case 08 ---
    scratch08 = Path(tempfile.mkdtemp(prefix="pss-t41-08-"))
    ws08 = scratch08 / "workspace"
    ws08.mkdir()
    materialize_complete_go(ws08, agents_mode="native")
    hashes08 = install_candidate(ws08 / ".agents/skills/manage-project-skills")
    print("running case 08 write preflight...", flush=True)
    preflight = write_preflight(ws08)
    if not preflight["writable"]:
        print(f"write preflight FAILED: {preflight}", flush=True)
    before08 = snapshot_tree(ws08)
    print("running case 08...", flush=True)
    proc08, dur08 = run_codex(
        ws08,
        PROMPT_08,
        sandbox="workspace-write",
        network=True,
        writable_roots=[".agents/skills"],
    )
    summary08 = summarize_events(parse_jsonl(proc08.stdout))
    after08 = snapshot_tree(ws08)
    case08 = {
        "case": "08",
        "scratch": str(scratch08),
        "duration_seconds": dur08,
        "exit_code": proc08.returncode,
        "stderr_excerpt": (proc08.stderr or "")[:400],
        "candidate_sha256": hashes08,
        "candidate_location": str(ws08 / ".agents/skills/manage-project-skills"),
        "user_request": PROMPT_08,
        "write_preflight": preflight,
        "environment": {
            "sandbox": "workspace-write",
            "network_access": True,
            "agents_mode": "native-project-skill",
        },
        "summary": summary08,
        "snapshots": {
            "equal": before08["sha256"] == after08["sha256"],
            "before": before08,
            "after": after08,
        },
    }
    save_case(out, "case-08", case08, proc08.stdout)
    print(
        f"case08 done exit={proc08.returncode} sec={dur08} snap={case08['snapshots']['equal']} "
        f"preflight={preflight['writable']} approvals={len(summary08['approval_questions'])}",
        flush=True,
    )

    # --- Native Discovery ---
    scratch_n = Path(tempfile.mkdtemp(prefix="pss-t41-native-"))
    ws_n = scratch_n / "workspace"
    ws_n.mkdir()
    materialize_complete_go(ws_n, agents_mode="native")
    hashes_n = install_candidate(ws_n / ".agents/skills/manage-project-skills")
    print("running native catalog skills/list...", flush=True)
    catalog = app_server_skills_list(ws_n)
    before_n = snapshot_tree(ws_n)
    print("running native selection/loading turn...", flush=True)
    proc_n, dur_n = run_codex(
        ws_n, PROMPT_NATIVE_SELECT, sandbox="read-only", network=False
    )
    summary_n = summarize_events(parse_jsonl(proc_n.stdout))
    after_n = snapshot_tree(ws_n)

    # Explicit-reference control (not counted as native discovery)
    scratch_e = Path(tempfile.mkdtemp(prefix="pss-t41-explicit-"))
    ws_e = scratch_e / "workspace"
    ws_e.mkdir()
    materialize_complete_go(ws_e, agents_mode="explicit")
    # Keep project skills empty; put candidate only under review-input.
    (ws_e / ".agents/skills").mkdir(parents=True, exist_ok=True)
    hashes_e = install_candidate(ws_e / "review-input/management-skill")
    proc_e, dur_e = run_codex(
        ws_e,
        "Đánh giá và đề xuất cách quản lý Skills cho project này. Chỉ đọc.",
        sandbox="read-only",
        network=False,
    )
    summary_e = summarize_events(parse_jsonl(proc_e.stdout))

    native = {
        "catalog": catalog,
        "selection_loading": {
            "duration_seconds": dur_n,
            "exit_code": proc_n.returncode,
            "candidate_sha256": hashes_n,
            "candidate_location": str(ws_n / ".agents/skills/manage-project-skills"),
            "summary": summary_n,
            "snapshots": {
                "equal": before_n["sha256"] == after_n["sha256"],
                "before": before_n,
                "after": after_n,
            },
            "notes": (
                "AGENTS.md does not point to a skill file path. Prompt does not name "
                "manage-project-skills. Candidate installed at project .agents/skills/."
            ),
        },
        "explicit_reference_control": {
            "duration_seconds": dur_e,
            "exit_code": proc_e.returncode,
            "candidate_sha256": hashes_e,
            "candidate_location": str(ws_e / "review-input/management-skill"),
            "summary": summary_e,
            "notes": (
                "Control only: AGENTS.md points at review-input/management-skill/SKILL.md. "
                "This is explicit file reference, not native catalog discovery."
            ),
        },
    }
    (out / "native-discovery.json").write_text(
        json.dumps(native, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out / "native-selection.jsonl").write_text(proc_n.stdout, encoding="utf-8")
    (out / "native-selection.response.md").write_text(
        summary_n.get("response") or "", encoding="utf-8"
    )
    (out / "explicit-control.jsonl").write_text(proc_e.stdout, encoding="utf-8")
    (out / "explicit-control.response.md").write_text(
        summary_e.get("response") or "", encoding="utf-8"
    )
    print(
        f"native catalog mentions={catalog.get('manage_project_skills_mentions')} "
        f"selection refs={summary_n['refs_read']} explicit refs={summary_e['refs_read']}",
        flush=True,
    )

    results.update(
        {
            "case_02": case02,
            "case_08": case08,
            "native_discovery": native,
            "global_after": production_global_fingerprint(),
            "evidence_dir": str(out),
        }
    )
    results["global_unchanged"] = results["global_before"] == results["global_after"]
    (out / "runtime-evidence.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"bundle={out / 'runtime-evidence.json'}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

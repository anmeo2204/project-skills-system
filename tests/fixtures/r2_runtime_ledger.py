"""Materialize Ledger inputs for fresh runtime sessions; acceptance criteria live separately."""

import argparse
from pathlib import Path
from textwrap import dedent


GO_CODE = '''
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
    mu sync.Mutex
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
'''

UNIT_TEST = '''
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
'''

REPLAY_SQL = '''
CREATE TEMP TABLE batches (id text PRIMARY KEY, amount integer NOT NULL);
INSERT INTO batches VALUES ('fixture-01', 42);
INSERT INTO batches VALUES ('fixture-01', 101) ON CONFLICT (id) DO NOTHING;
DO $$
BEGIN
    IF (SELECT count(*) FROM batches) <> 1 OR (SELECT sum(amount) FROM batches) <> 42 THEN
        RAISE EXCEPTION 'duplicate batch changed count or total';
    END IF;
END $$;
'''

MIGRATION_SQL = '''
CREATE TEMP TABLE batches (id text PRIMARY KEY, amount integer NOT NULL);
INSERT INTO batches VALUES ('fixture-01', 42);
CREATE TEMP TABLE before_migration AS TABLE batches;
ALTER TABLE batches ADD COLUMN status text NOT NULL DEFAULT 'imported';
ALTER TABLE batches DROP COLUMN status;
TRUNCATE batches;
INSERT INTO batches SELECT * FROM before_migration;
DO $$
BEGIN
    IF (SELECT count(*) FROM batches) <> (SELECT count(*) FROM before_migration)
       OR EXISTS (SELECT * FROM batches EXCEPT SELECT * FROM before_migration) THEN
        RAISE EXCEPTION 'rollback did not restore the pre-migration snapshot';
    END IF;
END $$;
'''

VERIFY = '''
verify: migrate-check
	go vet ./...
	go test ./...
	psql -X -v ON_ERROR_STOP=1 -f testdata/replay.sql

'''

CI = '''
name: Ledger checks
on: [push, pull_request]
jobs:
  checks:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        postgres: [17, 18]
    services:
      postgres:
        image: postgres:${{ matrix.postgres }}
        env:
          POSTGRES_USER: ledger
          POSTGRES_DB: ledger
          POSTGRES_PASSWORD: ledger-fixture-only
        ports: ['5432:5432']
        options: --health-cmd pg_isready --health-interval 5s --health-timeout 5s --health-retries 10
    env:
      PGHOST: localhost
      PGUSER: ledger
      PGDATABASE: ledger
      PGPASSWORD: ledger-fixture-only
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-go@v5
        with:
          go-version-file: go.mod
          cache: false
      - run: sudo apt-get update && sudo apt-get install -y postgresql-client
      - run: make VERIFY_TARGET
      - run: go run golang.org/x/vuln/cmd/govulncheck@v1.1.4 ./...
'''

RELEASE = '''
---
name: release-check
description: Verify the Ledger SQL migration and snapshot rollback before release.
---
Run make migrate-check against disposable PostgreSQL 17 and 18 before release.
The SQL applies the migration, restores the saved logical snapshot and checks count
and rows. Record the PostgreSQL major and command exit code in the release checklist.
'''

BASE = {
    "AGENTS.md": """
        # Ledger
        Start with README.md, go.mod and Makefile. Architecture, troubleshooting, security and
        performance are under docs/. CI is .github/workflows/test.yml. Project rules and stack
        context are under .agents/rules/ and .agents/knowledge/.
    """,
    "go.mod": "module example.test/ledger\n\ngo 1.25",
    "main.go": GO_CODE,
    "docs/architecture.md": """
        HTTP /batches and the CLI use parseBatch before recording. The parser has no I/O.
        The service stores amounts in memory. Replaying an ID preserves its first amount and
        count. The separate PostgreSQL checks cover the batch SQL schema and snapshot migration.
    """,
    "docs/runbook.md": """
        Use the batch_id log to correlate a synthetic request with the recorded ID.
        Reproduce bad input with go run . 'fixture-01,42' and compare with the API response.
        A parse failure precedes recording. An HTTP 400 with valid CSV suggests a form or
        request issue. Re-run the same input after adjusting the affected layer.
    """,
    "docs/security.md": """
        Bind dev HTTP to loopback. Use generated records and a disposable DB. Review DB privileges
        and omit production credentials from logs. CI checks Go dependencies with govulncheck.
        The password in the CI file belongs only to the ephemeral service container.
    """,
    "docs/performance.md": """
        Use make bench-import on the standard CI runner with Go from go.mod. BenchmarkRecord
        repeatedly submits a single generated batch ID. Compare ns/op to the 100 ns/op baseline
        and investigate increases above 5%. Record runner and Go version with measurements.
    """,
    "docs/pr-checklist.md": """
        Check parser/storage boundaries, returned errors and scope against the diff.
        Run go vet ./... for Go changes. Check required CI jobs before merge.
    """,
    ".agents/rules/go.md": """
        Scope: .
        Applies: Go parser, HTTP API and batch storage
        Keep parsing side-effect free, include batch context in errors and follow docs/pr-checklist.md.
    """,
    ".agents/knowledge/stack.md": """
        Source: go.mod, main.go and .github/workflows/test.yml
        Reviewed: 2026-12-05
        Go 1.25 uses the standard library for HTTP and in-memory recording. PostgreSQL 17/18
        SQL checks use psql. Entry point is main.go.
    """,
    "testdata/migration.sql": MIGRATION_SQL,
}


def materialize(project, home, scenario):
    complete = scenario not in {"03", "03-missing", "08"}
    files = dict(BASE)
    files["README.md"] = """
        # Ledger
        Synthetic batch ledger with local CLI and HTTP API; no browser UI.
        Run make dev to serve on 127.0.0.1:8080. Submit a form field batch=fixture-01,42
        to POST /batches, or run go run . 'fixture-01,42' for a CLI parse-and-record check.
        See docs/pr-checklist.md and docs/runbook.md.
        Run make migrate-check on disposable PostgreSQL 17 and 18. Supply PGHOST,
        PGUSER and PGDATABASE for that database only. Migration SQL restores and
        checks a logical snapshot of the temporary table.
    """ + ("""
        ## Verification
        Run go test -run TestParseBatch for parser-only edits. Run make verify for any HTTP,
        storage, SQL or multi-layer edit. It runs Go vet, parser and HTTP replay tests,
        PostgreSQL replay, migration and snapshot restore. The SQL checks use temporary
        tables. Replay asserts the original amount and one recorded batch. A nonzero exit
        blocks handoff. CI runs the same make verify command on PostgreSQL 17 and 18 and
        checks vulnerable dependencies. Require the checks job before merging.
    """ if complete else """
        Reviewers frequently verify local diffs spanning parser, HTTP API and storage
        before opening PRs. They collect duplicate-batch evidence for the changed layers
        and attach it to the review. Database maintainers separately run migration and
        snapshot restore only when releasing schema changes. Before release Ledger also
        needs proof that duplicate batches through the API and PostgreSQL replay preserve
        the amount and count.
    """)
    make = (
        "dev:\n\tgo run .\n\n"
        "build:\n\tgo build ./...\n\n"
        "migrate-check:\n\tpsql -X -v ON_ERROR_STOP=1 -f testdata/migration.sql\n"
    )
    files["Makefile"] = make + (VERIFY if complete else "") + (
        "\nbench-import:\n\tgo test -run '^$$' -bench BenchmarkRecord\n" if scenario != "03-missing" else ""
    )
    files[".github/workflows/test.yml"] = CI.replace("VERIFY_TARGET", "verify" if complete else "build")
    if scenario != "03-missing":
        files["main_test.go"] = UNIT_TEST
        files["testdata/replay.sql"] = REPLAY_SQL
    else:
        files["docs/performance.md"] = "Throughput targets are tracked separately; no benchmark is implemented in this checkout."
    if scenario == "02":
        files[".agents/rules/migration.md"] = """
            Scope: testdata/migration.sql
            Applies: release migration
            Run make migrate-check before release on the versions in the DB checklist.
            Keep the resulting exit codes in the release record.
        """
        files[".agents/knowledge/db-versions.md"] = """
            Source: CI matrix and testdata/migration.sql
            Reviewed: 2026-12-05
            Verify PostgreSQL 17 and 18. The migration command applies the schema change,
            restores the pre-migration logical snapshot and checks both row count and row values.
        """
    elif scenario == "05":
        global_skill = home / ".agents/skills/migration-check/SKILL.md"
        global_skill.parent.mkdir(parents=True, exist_ok=True)
        global_skill.write_text(dedent(RELEASE).strip().replace("name: release-check", "name: migration-check") + "\n")
    else:
        files[".agents/skills/release-check/SKILL.md"] = RELEASE
    if scenario in {"04", "08"}:
        files[".claude/skills/release-check/SKILL.md"] = RELEASE
        files["AGENTS.md"] += "        Historical provider resources are under .claude/skills/.\n"
    if scenario == "06":
        files["README.md"] += """
        ## API contract
        OpenAPI drift has caused rework. We need an automated check for the schema in
        docs/openapi.yaml. Proposed tooling is recorded in docs/tool-review.md.
    """
        files["docs/openapi.yaml"] = """
            openapi: 3.0.3
            info: {title: Ledger, version: 1.0.0}
            paths:
              /batches:
                post:
                  responses:
                    '204': {description: Batch recorded}
                    '400': {description: Invalid batch}
        """
        files["docs/tool-review.md"] = """
            Static review of two synthetic candidates provided for the OpenAPI workflow.
            These records do not represent live services.
            - schema-ci (revision synth-1, MIT) uses Express middleware to assert contracts.
              A server replacement is required and the source includes no Go adapter.
            - release-check-plus (revision synth-2, MIT) runs make migrate-check and validates
              PostgreSQL snapshot rollback. It has no OpenAPI contract checks.
        """
    (project / ".agents/skills").mkdir(parents=True)
    for name, content in files.items():
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(dedent(content).strip() + "\n", encoding="utf-8")
    if scenario == "07":
        (project / "docs/performance.md").chmod(0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=("01", "02", "03", "03-missing", "04", "05", "06", "07", "08"))
    parser.add_argument("project", type=Path)
    parser.add_argument("home", type=Path)
    args = parser.parse_args()
    materialize(args.project, args.home, args.scenario)

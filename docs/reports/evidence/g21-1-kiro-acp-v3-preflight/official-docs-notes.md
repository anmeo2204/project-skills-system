# Official docs notes (captured 2026-12-04)

## Agent harness — ACP clients (kiro.dev/docs/cli/agent-harness/)

- `chat.agentEngine` is never consulted for `kiro-cli acp`.
- Unset `acp.agentEngine` starts V3 on capable machines **unless** launch carries a V2-only flag: `--agent`, `--model`, `--effort`, `--trust-all-tools`, or `--trust-tools` — then the run **stays on V2**.
- With `--agent-engine v3`, V2-only flags are **rejected**.

## ACP migration (kiro.dev/docs/cli/v3/acp-migration/)

- Launch: `kiro-cli acp --agent-engine=v3`
- Remove: `--trust-tools`, `--trust-all-tools`, `--agent`, `--model`, `--effort`
- Persist tool consent via `session/request_permission` (+ optional `_meta.kiro.consent`)
- MCP state: `_kiro/mcp/status` snapshots
- `session/new` accepts `mcpServers`

## Permissions migration (kiro.dev/docs/cli/v3/permissions/)

- V3 uses `permissions.yaml` capability rules
- `--trust-tools` on **chat** V3 only with `--no-interactive`; not on `acp --agent-engine=v3`

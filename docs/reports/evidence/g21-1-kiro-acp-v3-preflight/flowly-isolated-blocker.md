# Flowly MCP under ACP V3 — isolated verification blocker

- `~/.kiro/settings/mcp.json` has `"mcpServers": {}` — Flowly is not a Kiro-native MCP entry.
- Production Flowly tools are expected to arrive via Paseo MCP injection into ACP `session/new` `mcpServers` (Paseo docs: ACP providers receive tools through MCP; plugin hooks can inject servers).
- Isolated `kiro-cli acp --agent-engine=v3` with `mcpServers: []` therefore cannot discover Flowly tools without either:
  1. Changing production Paseo Kiro launch / opening a production Paseo Kiro session (forbidden in this preflight), or
  2. Standing up an isolated Paseo daemon (blocked previously by `EADDRINUSE :6767` without stopping production).
- Existing `~/.kiro/settings/permissions.yaml` already contains `{ capability: mcp, match: ["flowly/*"], effect: allow }` — relevant once Flowly MCP is injected under V3, but **not exercised** in isolation here.

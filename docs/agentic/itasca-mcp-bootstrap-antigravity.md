# itasca-mcp Bootstrap (Antigravity)

Use this profile when the client is Google Antigravity (Antigravity CLI `agy`, Desktop App, or IDE).

## Step 1 (Antigravity) - Configure MCP

[AGENT]

**Primary (CLI):** `agy mcp add` writes to the global user-level config (`~/.gemini/config/mcp_config.json`, shared across all workspaces and Antigravity surfaces). There is no scope flag — it is user-scoped by design:

```bash
agy mcp add itasca-mcp uvx itasca-mcp
```

If `uvx` is unavailable: `agy mcp add itasca-mcp uv tool run itasca-mcp`. (Use `--` before the command only if the command or an argument starts with `-`.) If `agy mcp add` is unavailable on an older build, run `agy mcp add --help` to confirm, then use the file fallback below.

**Fallback (edit global config file):** `~/.gemini/config/mcp_config.json` — Windows: `%USERPROFILE%\.gemini\config\mcp_config.json` (resolves the home directory directly, not `%APPDATA%`). Add/merge this entry under the top-level `mcpServers` key (command and args must be split):

```json
{
  "mcpServers": {
    "itasca-mcp": {
      "command": "uvx",
      "args": ["itasca-mcp"]
    }
  }
}
```

If `uvx` is unavailable, fallback to:

```json
{
  "mcpServers": {
    "itasca-mcp": {
      "command": "uv",
      "args": ["tool", "run", "itasca-mcp"]
    }
  }
}
```

[USER ACTION REQUIRED]

Always close and reopen the Antigravity session before continuing.

Optional verification:

- In terminal: `agy mcp list`
- In Antigravity UI: Additional Options (`...`) → MCP Servers

## Continue with common bootstrap

After Step 1, continue from Step 2 in:

- `docs/agentic/itasca-mcp-bootstrap.md`

# Change the bridge port

[English](change-port.md) | [简体中文](change-port.zh-CN.md)

The bridge listens on port 9001, and the MCP server looks for it there. To use another port, set it on both sides.

## 1. Start the bridge on the new port

In the engine's IPython console:

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start(port=9002)
```

The banner shows the address: `URL:      http://localhost:9002`.

If a bridge is already running in this engine, stop it first with `itasca_mcp_bridge.stop()`.

## 2. Point the MCP server at it

Add `--bridge-port` to the server's arguments:

```bash
# Claude Code
claude mcp add itasca-mcp -- uvx itasca-mcp --bridge-port 9002

# Codex / Codex-cli
codex mcp add itasca-mcp -- uvx itasca-mcp --bridge-port 9002

# Antigravity CLI
agy mcp add itasca-mcp -- uvx itasca-mcp --bridge-port 9002
```

Or in the MCP config file:

```json
{
  "mcpServers": {
    "itasca-mcp": {
      "command": "uvx",
      "args": ["itasca-mcp", "--bridge-port", "9002"]
    }
  }
}
```

If `itasca-mcp` is already registered, change that entry: edit its `args` in the config file, or remove it and add it again.

Restart your AI agent.

## Check

`itasca_mcp_bridge.status()` in the engine console reports `'port': 9002`. Then ask the agent to call `itasca_execute_code`.

## Other ways to give the address

- `--bridge-url http://localhost:9002` takes the whole URL.
- The environment variable `ITASCA_MCP_BRIDGE_URL` takes the same URL.

`--bridge-port` replaces the port of either.

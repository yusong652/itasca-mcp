# Run several engines at once

[English](multiple-engines.md) | [简体中文](multiple-engines.zh-CN.md)

One agent can work with several engine processes at the same time: PFC next to FLAC, or two PFC runs side by side. Each engine gets its own bridge on its own port, and each bridge gets its own MCP server entry.

Several engines run at the same time. With one engine, several tasks can still queue and run one after another: see [Submit several tasks and let them queue](queue-tasks.md).

## 1. Open each engine in its own project folder

Each bridge keeps its log and task history in `.itasca-mcp-bridge/`, under the engine's working directory at the time the bridge starts.

## 2. Start a bridge in each engine, on different ports

In the first engine's IPython console:

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()            # port 9001
```

In the second:

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start(port=9002)
```

## 3. Register one MCP server per bridge

Give each entry its own name and its bridge's port:

```bash
# Claude Code
claude mcp add itasca-pfc -- uvx itasca-mcp --bridge-port 9001
claude mcp add itasca-flac -- uvx itasca-mcp --bridge-port 9002

# Codex / Codex-cli
codex mcp add itasca-pfc -- uvx itasca-mcp --bridge-port 9001
codex mcp add itasca-flac -- uvx itasca-mcp --bridge-port 9002

# Antigravity CLI
agy mcp add itasca-pfc -- uvx itasca-mcp --bridge-port 9001
agy mcp add itasca-flac -- uvx itasca-mcp --bridge-port 9002
```

Or in the MCP config file:

```json
{
  "mcpServers": {
    "itasca-pfc": {
      "command": "uvx",
      "args": ["itasca-mcp", "--bridge-port", "9001"]
    },
    "itasca-flac": {
      "command": "uvx",
      "args": ["itasca-mcp", "--bridge-port", "9002"]
    }
  }
}
```

The `itasca-mcp` entry from first-time setup already points at port 9001. Keep it for that engine, or replace it with a named entry.

Restart your AI agent.

## 4. Tell the agent which is which

The agent sees the seven tools once per entry, labelled with the entry's name. Say what each one is at the start of the session, for example: "`itasca-pfc` is PFC3D and `itasca-flac` is FLAC3D."

The documentation tools are the same in every entry; the engine is chosen by their `software` parameter.

## Check

Ask the agent to run this through each entry:

```python
import os
print(os.getcwd())
```

Each one prints its own project folder.

## Without an entry per engine

An agent that can run shell commands can also reach each bridge over HTTP, with no MCP entry per engine: see [Let the agent call the bridge over HTTP](bridge-http.md).

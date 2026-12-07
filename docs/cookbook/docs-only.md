# Use itasca-mcp for documentation only

[English](docs-only.md) | [简体中文](docs-only.zh-CN.md)

The two documentation tools work without an engine: no ITASCA software installed, no bridge. An agent with only the MCP server registered can look up commands, the Python API, FISH intrinsics and reference docs for PFC, FLAC, 3DEC, MPoint and MassFlow, for example while writing or reviewing a script on a machine that has no license.

## On your own machine

Register the MCP server and stop there:

```bash
# Claude Code
claude mcp add itasca-mcp -- uvx itasca-mcp

# Codex / Codex-cli
codex mcp add itasca-mcp -- uvx itasca-mcp

# Antigravity CLI
agy mcp add itasca-mcp uvx itasca-mcp
```

The other agents register it as in the [README](../../README.md#manual-setup). Then ask, for example:

```text
Look up the PFC command for creating balls and the keywords it takes, in the 7.0 docs.
```

The agent picks the engine and the version in its calls; the version defaults to 9.0.

## One server for several people

The server can also listen on HTTP, so one instance serves a group and nobody installs anything:

```bash
uvx itasca-mcp --transport http --host 0.0.0.0 --port 8000
```

Each agent registers the address, which ends in `/mcp`:

```bash
# Claude Code
claude mcp add --transport http itasca-docs http://<server>:8000/mcp

# Codex / Codex-cli
codex mcp add itasca-docs --url http://<server>:8000/mcp

# Antigravity CLI
agy mcp add itasca-docs http://<server>:8000/mcp
```

Two things to know before others can reach it:

- **Run it on a machine without an engine.** The execution tools are listed too; with no bridge to reach they answer `bridge_unavailable`.
- **The server has no login of its own.** On a public address, put it behind a reverse proxy that adds HTTPS and whatever access control you want.

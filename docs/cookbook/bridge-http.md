# Let the agent call the bridge over HTTP

[English](bridge-http.md) | [简体中文](bridge-http.zh-CN.md)

The bridge answers plain HTTP requests, so an agent that can run shell commands can reach an engine without an MCP entry for it. Start the engine's bridge on a free port and tell the agent the address: nothing is registered and the agent is not restarted. This is the quick way to bring a second or third engine into a session that is already running.

## 1. Start a bridge in each engine, on different ports

Open each engine in its own project folder. In the first engine's IPython console:

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()            # port 9001
```

In the second:

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start(port=9002)
```

## 2. Tell the agent the addresses

Say which engine is where and that it should send HTTP requests, for example:

```text
PFC3D is at http://localhost:9001 and FLAC3D is at http://localhost:9002.
Both are itasca-mcp bridges: send them HTTP requests with curl.
```

The agent works out the rest. A request is a `POST` to the name of a command, with a JSON body:

```bash
curl -s http://localhost:9002/execute_code -d '{"code": "import os\nprint(os.getcwd())"}'
```

```json
{"type": "execute_code_result", "request_id": "unknown", "execution_path": "queue", "status": "success", "message": "Code executed successfully", "data": {"output": "/workspace\n", "result": null}}
```

The commands are the ones behind the execution tools: `execute_code`, `execute_task`, `check_task_status`, `interrupt_task`, and `list_tasks`. An agent finds their fields by trying: an error reply names the field that is missing, or lists the available commands. They are also listed in the [bridge README](https://github.com/yusong652/itasca-mcp-bridge#http-protocol).

## What the MCP server still does

- **Documentation.** The documentation tools come from the `itasca-mcp` entry and need no bridge, so keep that entry.
- **What you do in the GUI.** The MCP tools attach your GUI activity to each response. Over HTTP the agent asks for it with the `console_history` command when it needs it.

## Check

Open `http://localhost:9002/health` in a browser. The bridge answers with its version:

```json
{"status": "success", "version": "0.6.18", "runtime_mode": "gui"}
```

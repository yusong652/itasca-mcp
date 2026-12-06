# 让智能体直接用 HTTP 调用 bridge

[English](bridge-http.md) | [简体中文](bridge-http.zh-CN.md)

bridge 接受普通的 HTTP 请求，所以只要智能体能运行 shell 命令，不为某个引擎注册 MCP 服务也能操作它。在空闲端口上启动这个引擎的 bridge，把地址告诉智能体即可：不需要注册，也不用重启智能体。想在进行中的会话里再接入第二、第三个引擎，这是最快的办法。

## 1. 在每个引擎里启动 bridge，端口各不相同

每个引擎打开各自的项目文件夹。在第一个引擎的 IPython 控制台里：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()            # 端口 9001
```

在第二个里：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start(port=9002)
```

## 2. 把地址告诉智能体

说明哪个引擎在哪个地址，并让它发 HTTP 请求，例如：

```text
PFC3D 在 http://localhost:9001，FLAC3D 在 http://localhost:9002。
它们都是 itasca-mcp 的 bridge，用 curl 给它们发 HTTP 请求。
```

剩下的智能体自己能弄清楚。一个请求就是向命令名 `POST` 一段 JSON：

```bash
curl -s http://localhost:9002/execute_code -d '{"code": "import os\nprint(os.getcwd())"}'
```

```json
{"type": "execute_code_result", "request_id": "unknown", "execution_path": "queue", "status": "success", "message": "Code executed successfully", "data": {"output": "/workspace\n", "result": null}}
```

命令就是执行工具背后的那几个：`execute_code`、`execute_task`、`check_task_status`、`interrupt_task` 和 `list_tasks`。字段不用事先告诉智能体，它试一下就知道：报错会指出缺了哪个字段，或者列出可用的命令。[bridge 的 README](https://github.com/yusong652/itasca-mcp-bridge/blob/main/README.zh-CN.md#http-协议) 里也有完整的列表。

## 仍然由 MCP 服务提供的

- **文档。** 文档工具来自 `itasca-mcp` 这一项注册，不需要 bridge，所以这一项要保留。
- **你在 GUI 里的操作。** MCP 工具会把你在 GUI 里的操作附在每次响应里。走 HTTP 时，智能体需要的时候用 `console_history` 命令去取。

## 验证

用浏览器打开 `http://localhost:9002/health`，bridge 会返回它的版本：

```json
{"status": "success", "version": "0.6.18", "runtime_mode": "gui"}
```

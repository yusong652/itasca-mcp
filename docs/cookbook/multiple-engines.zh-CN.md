# 同时运行多个引擎

[English](multiple-engines.md) | [简体中文](multiple-engines.zh-CN.md)

一个智能体可以同时操作多个引擎进程：PFC 和 FLAC 并排，或者两个 PFC 同时跑。每个引擎有自己的 bridge 和端口，每个 bridge 对应一项 MCP 服务注册。

多个引擎是同时算。只有一个引擎时，多个任务也可以排队一个接一个地算：见[一次提交多个任务，排队运行](queue-tasks.zh-CN.md)。

## 1. 每个引擎打开各自的项目文件夹

每个 bridge 的日志和任务历史存放在 `.itasca-mcp-bridge/` 里，位于 bridge 启动时引擎的工作目录下。

## 2. 在每个引擎里启动 bridge，端口各不相同

在第一个引擎的 IPython 控制台里：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()            # 端口 9001
```

在第二个引擎里：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start(port=9002)
```

## 3. 每个 bridge 注册一项 MCP 服务

每一项用不同的名字，并指向各自 bridge 的端口：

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

或者写在 MCP 配置文件里：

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

首次配置时注册的 `itasca-mcp` 已经指向 9001 端口。可以留给那个引擎用，也可以换成带名字的一项。

重启你的 AI 智能体。

## 4. 告诉智能体哪个是哪个

智能体会看到每一项各有一套七个工具，以该项的名字区分。会话开始时说明各自是什么，例如：「`itasca-pfc` 是 PFC3D，`itasca-flac` 是 FLAC3D。」

文档工具在每一项里都一样，查哪个引擎由它们的 `software` 参数决定。

## 验证

让智能体通过每一项分别运行：

```python
import os
print(os.getcwd())
```

每一项打印出各自的项目文件夹。

## 不为每个引擎单独注册

能运行 shell 命令的智能体也可以直接用 HTTP 访问每个 bridge，不需要逐个引擎注册 MCP 服务：见[让智能体直接用 HTTP 调用 bridge](bridge-http.zh-CN.md)。

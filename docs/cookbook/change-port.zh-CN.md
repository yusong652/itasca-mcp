# 更换 bridge 端口

[English](change-port.md) | [简体中文](change-port.zh-CN.md)

bridge 默认监听 9001 端口，MCP 服务也默认连这个端口。要换端口，两边都要设置。

## 1. 在新端口上启动 bridge

在引擎的 IPython 控制台里运行：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start(port=9002)
```

启动横幅里会显示地址：`URL:      http://localhost:9002`。

如果这个引擎里已经有 bridge 在运行，先用 `itasca_mcp_bridge.stop()` 停掉。

## 2. 让 MCP 服务连到新端口

在 MCP 服务的参数里加上 `--bridge-port`：

```bash
# Claude Code
claude mcp add itasca-mcp -- uvx itasca-mcp --bridge-port 9002

# Codex / Codex-cli
codex mcp add itasca-mcp -- uvx itasca-mcp --bridge-port 9002

# Antigravity CLI
agy mcp add itasca-mcp -- uvx itasca-mcp --bridge-port 9002
```

或者写在 MCP 配置文件里：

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

如果 `itasca-mcp` 已经注册过，改的是原来那一项：在配置文件里改它的 `args`，或者删掉后重新添加。

重启你的 AI 智能体。

## 验证

在引擎控制台里运行 `itasca_mcp_bridge.status()`，结果里有 `'port': 9002`。然后让智能体调用 `itasca_execute_code`。

## 指定地址的其他方式

- `--bridge-url http://localhost:9002`：给出完整 URL。
- 环境变量 `ITASCA_MCP_BRIDGE_URL`：同样给出完整 URL。

`--bridge-port` 会替换这两者中的端口。

<p align="center">
  <img src="https://raw.githubusercontent.com/yusong652/itasca-mcp/assets/header.webp" alt="itasca-mcp" width="70%">
</p>

# itasca-mcp

[English](https://github.com/yusong652/itasca-mcp/blob/main/README.md) | [简体中文](https://github.com/yusong652/itasca-mcp/blob/main/README.zh-CN.md)

[![CI](https://github.com/yusong652/itasca-mcp/actions/workflows/test.yml/badge.svg)](https://github.com/yusong652/itasca-mcp/actions/workflows/test.yml)
[![PyPI](https://img.shields.io/pypi/v/itasca-mcp)](https://pypi.org/project/itasca-mcp/)
[![Downloads](https://static.pepy.tech/badge/itasca-mcp)](https://pepy.tech/project/itasca-mcp)
[![GitHub stars](https://img.shields.io/github/stars/yusong652/itasca-mcp)](https://github.com/yusong652/itasca-mcp/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/yusong652/itasca-mcp/blob/main/LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)

`itasca>model new ;now, with LLM.`

**itasca-mcp** 通过 [Model Context Protocol](https://modelcontextprotocol.io/) 将 AI 智能体连接到 [ITASCA](https://www.itascacg.com/) 的地质力学数值模拟软件 —— PFC、FLAC、3DEC、MPoint、MassFlow。通过自然语言对话即可浏览文档、运行仿真和执行代码。

`itasca>model solve ;LLM solves.`

![itasca-mcp demo](https://raw.githubusercontent.com/yusong652/itasca-mcp/assets/itasca-mcp.gif)

## 为什么用 itasca-mcp

- **智能体与引擎进程分离** — 引擎不必成为智能体的子进程：它保留完整的 GUI，同一个模拟可以跨会话、跨智能体使用
- **GUI 人机交互** — 智能体看得到你在引擎 GUI 里的操作，你也看得到它运行和修改的内容，双方同时在同一个引擎里工作
- **任务运行时 REPL 依然可用** — 仿真运行中，智能体可以随时查看引擎状态和中间结果，无需停止任务
- **长时仿真作为后台任务** — 智能体提交脚本、跟踪进度，并可随时中断；引擎状态保留，可以调整后接着算
- **可搜索、可浏览的引擎文档** — 覆盖各引擎、各版本的命令、Python API、FISH 内置函数与参考文档；智能体在写代码前先查清引擎支持什么，减少幻觉命令
- **多客户端兼容** — 支持 Claude Code、Codex CLI、Antigravity CLI、GitHub Copilot CLI、OpenCode、toyoura-nagisa 等 MCP 客户端

## 工具（7）

**2 个文档工具** — 按路径浏览、按关键词搜索所选引擎的命令、Python API、FISH 内置函数及参考文档。不启动引擎也能用。

**5 个执行工具** — 交互式 REPL、任务提交、进度监控、中断和历史浏览。需要 bridge：一个在引擎内运行的 Python 小包。

## 首次启动配置

### 前置条件

- 已安装一个 **ITASCA 引擎** —— PFC、FLAC、3DEC、MPoint 或 MassFlow。推荐 Subscription 版本（9.0 及以上）；也支持 PFC 6.0 / 7.0、FLAC 7.0 与 3DEC 7.0。
- 已安装 **[uv](https://docs.astral.sh/uv/getting-started/installation/)**（用于 `uvx`）
- 一个 **AI 智能体** —— Claude Code、Codex CLI、Antigravity CLI 或其他任意 MCP 客户端

### 智能体自动配置（推荐）

将以下文本复制给你的 AI 智能体，让它自动完成配置：

```text
请全程用中文与我交流。然后获取并完整按照这份引导指南执行（指南为英文，照其步骤操作即可）：
https://raw.githubusercontent.com/yusong652/itasca-mcp/main/docs/agentic/itasca-mcp-bootstrap.md
```

### 手动配置

<details>
<summary>三步：注册 MCP 服务、安装 bridge、启动 bridge</summary>

**1. 向你的智能体注册 MCP 服务。**

大多数智能体一条命令即可添加：

```bash
# Claude Code
claude mcp add itasca-mcp -- uvx itasca-mcp

# Codex / Codex-cli
codex mcp add itasca-mcp -- uvx itasca-mcp

# Antigravity CLI
agy mcp add itasca-mcp uvx itasca-mcp
```

或者手动填写MCP配置文件：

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

**2. 把 bridge 安装到引擎自带的 Python 里。** 在终端中，用引擎安装目录下自带的解释器运行 pip（Subscription 版本是 `exe64/python310`，6.0/7.0 是 `exe64/python36`）。以默认安装位置为例：

```powershell
# Subscription（最新版）
& "C:\Program Files\Itasca\Itasca Software Subscription\exe64\python310\python.exe" -m pip install --user -U itasca-mcp-bridge

# 7.0（以 FLAC3D 为例）
& "C:\Program Files\Itasca\FLAC3D700\exe64\python36\python.exe" -m pip install --user -U itasca-mcp-bridge
```

**3. 启动 bridge**：在引擎（PFC、FLAC、3DEC……）的 IPython 控制台里运行：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()
```

如果 pip 连不上 PyPI，可以改为把 [`addon.py`](https://github.com/yusong652/itasca-mcp/blob/main/addon.py) 的内容粘贴到引擎的 IPython 控制台里运行：它会安装 bridge（带镜像源回退）并直接启动。

</details>

### 验证

重启你的 AI 智能体，让它调用 `itasca_execute_code` 来验证连接是否正常。如果调用失败，见 bootstrap 指南的[故障排查章节](https://github.com/yusong652/itasca-mcp/blob/main/docs/agentic/itasca-mcp-bootstrap.md#troubleshooting)。

## 日常启动

完成首次配置之后，每次启动引擎只需要在 IPython 控制台里运行下面两行，bridge 起来后就可以继续用了：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()
```

`start()` 会先检查 PyPI 上是否有新版 bridge，有则自动升级再启动。MCP 客户端配置会一直保留。

无人值守时，AI 智能体也可以在引擎的 console 版本（`*_console.exe`）里自行启动 bridge，不带 GUI：见[不开 GUI 运行引擎](https://github.com/yusong652/itasca-mcp/blob/main/docs/cookbook/headless.zh-CN.md)。

## Cookbook

[Cookbook](https://github.com/yusong652/itasca-mcp/blob/main/docs/cookbook/README.zh-CN.md) 收录可以照着做的配方，每篇解决一件用 itasca-mcp 做的具体的事：怎么配置、怎么和智能体一起跑模拟、怎么在它之上做开发。面向已经跑通 itasca-mcp、想进一步用起来的用户，以及在其上开发智能体、skills 和工作流的开发者。

## 贡献

欢迎提交 PR 和 Issue！[贡献指南](https://github.com/yusong652/itasca-mcp/blob/main/CONTRIBUTING.zh-CN.md)说明改动该落在哪里以及文档语料的组织方式，
[源码安装指南](https://github.com/yusong652/itasca-mcp/blob/main/docs/development/source-install.zh-CN.md)说明如何从本地源码运行 itasca-mcp。

## 引用

如果你在研究中使用了 itasca-mcp，请引用介绍它的论文：

> Han, Y., Uzuoka, R., Ueda, K. (2026). Connecting AI Agents to Live Discrete Element Simulations via the Model Context Protocol. [arXiv:2611.33926](https://arxiv.org/abs/2611.33926).

```bibtex
@misc{han2026demmcp,
  title         = {Connecting {AI} Agents to Live Discrete Element Simulations via the {Model Context Protocol}},
  author        = {Han, Yusong and Uzuoka, Ryosuke and Ueda, Kyohei},
  year          = {2026},
  eprint        = {2611.33926},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CE},
  url           = {https://arxiv.org/abs/2611.33926}
}
```

## 许可证

MIT，详见 [LICENSE](https://github.com/yusong652/itasca-mcp/blob/main/LICENSE)。

<a href="https://glama.ai/mcp/servers/yusong652/itasca-mcp">
  <img width="200" height="105" src="https://glama.ai/mcp/servers/yusong652/itasca-mcp/badge" alt="itasca-mcp MCP server" />
</a>

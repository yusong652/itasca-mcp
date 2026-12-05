<p align="center">
  <img src="https://raw.githubusercontent.com/yusong652/itasca-mcp/assets/header.webp" alt="itasca-mcp" width="70%">
</p>

# itasca-mcp

[English](https://github.com/yusong652/itasca-mcp/blob/main/README.md) | [简体中文](https://github.com/yusong652/itasca-mcp/blob/main/README.zh-CN.md)

[![CI](https://github.com/yusong652/itasca-mcp/actions/workflows/test.yml/badge.svg)](https://github.com/yusong652/itasca-mcp/actions/workflows/test.yml)
[![PyPI](https://img.shields.io/pypi/v/itasca-mcp)](https://pypi.org/project/itasca-mcp/)
[![Downloads](https://static.pepy.tech/badge/itasca-mcp)](https://pepy.tech/project/itasca-mcp)
[![GitHub stars](https://img.shields.io/github/stars/yusong652/itasca-mcp)](https://github.com/yusong652/itasca-mcp/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)

`itasca>model new ;now, with LLM.`

**itasca-mcp** 通过 [Model Context Protocol](https://modelcontextprotocol.io/) 将 AI 智能体连接到 [ITASCA](https://www.itascacg.com/) 的地质力学数值模拟软件 —— PFC、FLAC、3DEC、MPoint、MassFlow。通过自然语言对话即可浏览文档、运行仿真和执行代码。

`itasca>model solve ;LLM solves.`

![itasca-mcp demo](https://raw.githubusercontent.com/yusong652/itasca-mcp/assets/itasca-mcp.gif)

## 为什么用 itasca-mcp

- **引擎是独立进程** — MCP 服务运行在智能体一侧，通过 HTTP 访问引擎内的 bridge，引擎不必成为智能体的子进程。引擎由你自己在 GUI 里启动；智能体会话结束后模型仍留在引擎里，换一个智能体可以接着用
- **GUI 人机交互** — 智能体跟得上你在引擎 GUI 里的操作（你运行的代码与命令、打开或编辑的 plot 与 dat 脚本文件、弹出的对话框），它运行或修改的文件也会出现在你的 Project 面板和编辑器里，你和智能体可以同时在同一个模型上工作
- **任务运行时 REPL 依然可用** — 仿真运行中也能执行代码，随时查看模型状态和中间结果，无需停止任务；也适合在写完整脚本前快速迭代
- **任务全生命周期管理** — 提交长时仿真、监控进度、中止运行中的任务、浏览历史任务
- **智能体可自主浏览的文档** — 智能体沿着引擎命令树自主发现能力与边界，减少幻觉命令；并在官方文档基础上补充了 plot items 参考文档
- **多引擎、多版本语料** — 覆盖 PFC、FLAC、3DEC、MPoint、MassFlow 的命令、Python API 与参考文档，涵盖各引擎的不同版本（PFC：6.0/7.0/9.0，FLAC：7.0/9.0，3DEC：7.0/9.0），通过 `software` 和 `version` 参数选择
- **多客户端兼容** — 支持 Claude Code、Codex CLI、Antigravity CLI、GitHub Copilot CLI、OpenCode、toyoura-nagisa 等 MCP 客户端

## 工具（7）

**2 个文档工具** — 按路径浏览、按关键词搜索所选引擎的命令、Python API、FISH 内置函数及参考文档。无需 bridge。

**5 个执行工具** — 交互式 REPL、任务提交、进度监控、中断和历史浏览。需要 bridge。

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

如果 pip 连不上 PyPI，可以改为把 [`addon.py`](addon.py) 的内容粘贴到引擎的 IPython 控制台里运行：它会安装 bridge（带镜像源回退）并直接启动。

</details>

### 验证

重启你的 AI 智能体，让它调用 `itasca_execute_code` 来验证连接是否正常。

## 日常启动

完成首次配置之后，每次启动引擎只需要在 IPython 控制台里运行下面两行，bridge 起来后就可以继续用了：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()
```

`start()` 会先检查 PyPI 上是否有新版 bridge，有则自动升级再启动。MCP 客户端配置会一直保留。

AI 智能体也可以通过引擎的 `console.exe` 自行启动 bridge。

## 会话中

引擎里有了模型之后，边做边和智能体说：

- *「模拟还在跑，不要中断任务，查一下当前的不平衡力」*
- *「把任务停下来，把墙的速度调低，从停下的地方接着算」*
- *「查一下文档里的 `plot` 命令，然后把当前模型的接触力链画出来」*
- *「我刚才在 console 里输入的命令好像有点问题，帮我看看」*

完整的模拟任务要像给同事交代工作那样写清目标、容差和约束。[论文](https://arxiv.org/abs/2611.33926)中标定会话的开场消息和完整对话记录存档在 [Zenodo](https://doi.org/10.5281/zenodo.23054301)。

## 故障排查

详见 bootstrap 指南中的[故障排查章节](docs/agentic/itasca-mcp-bootstrap.md#troubleshooting)。

## 开发

详见 [开发者指南：从源码安装与运行](docs/development/source-install.zh-CN.md)。

<a href="https://glama.ai/mcp/servers/yusong652/itasca-mcp">
  <img width="200" height="105" src="https://glama.ai/mcp/servers/yusong652/itasca-mcp/badge" alt="itasca-mcp MCP server" />
</a>

## 贡献

欢迎提交 PR 和 Issue！[贡献指南](CONTRIBUTING.zh-CN.md)说明改动该落在哪里以及文档语料的组织方式，
[开发者指南](docs/development/source-install.zh-CN.md)说明如何从源码安装。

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

MIT，详见 [LICENSE](LICENSE)。

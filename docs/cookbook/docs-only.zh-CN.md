# 只把 itasca-mcp 当文档工具用

[English](docs-only.md) | [简体中文](docs-only.zh-CN.md)

两个文档工具不需要引擎：不用安装 ITASCA 软件，也不用 bridge。智能体只要注册了 MCP 服务，就能查 PFC、FLAC、3DEC、MPoint 和 MassFlow 的命令、Python API、FISH 内置函数和参考文档，比如在一台没有 license 的机器上写脚本或审脚本的时候。

## 在自己的机器上

注册 MCP 服务，到此为止：

```bash
# Claude Code
claude mcp add itasca-mcp -- uvx itasca-mcp

# Codex / Codex-cli
codex mcp add itasca-mcp -- uvx itasca-mcp

# Antigravity CLI
agy mcp add itasca-mcp uvx itasca-mcp
```

其他智能体的注册方式见 [README](../../README.zh-CN.md#手动配置)。然后直接问，例如：

```text
查一下 PFC 7.0 文档里创建颗粒的命令，以及它有哪些关键字。
```

查哪个引擎、哪个版本由智能体在调用时选；版本默认是 9.0。

## 一个服务给多人用

MCP 服务也可以监听 HTTP，这样一个实例供一组人使用，其他人什么都不用装：

```bash
uvx itasca-mcp --transport http --host 0.0.0.0 --port 8000
```

每个智能体注册这个地址，地址以 `/mcp` 结尾：

```bash
# Claude Code
claude mcp add --transport http itasca-docs http://<server>:8000/mcp

# Codex / Codex-cli
codex mcp add itasca-docs --url http://<server>:8000/mcp

# Antigravity CLI
agy mcp add itasca-docs http://<server>:8000/mcp
```

让别人能访问之前，有两件事要知道：

- **放在没有引擎的机器上运行。** 执行工具也会列出来；连不到 bridge 时它们返回 `bridge_unavailable`。
- **服务本身没有登录。** 放到公网地址上时，前面加一层反向代理，由它提供 HTTPS 和你需要的访问控制。

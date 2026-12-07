# 不开 GUI 运行引擎

[English](headless.md) | [简体中文](headless.zh-CN.md)

每个引擎在 GUI 版本旁边都装有一个 console 版本（`*_console.exe`），bridge 在里面同样能运行，智能体可以自己把引擎启动起来。适合这些情况：

- 机器没有桌面：服务器、容器、远程作业
- 无人值守的任务，比如夜里跑的批量任务
- 引擎容易崩：智能体可以自己把它重新启动

bridge 需要已经装进引擎的 Python 里，和首次配置时一样。

## 启动

用一个两行的 data file 启动 console 版本：

```text
python import itasca_mcp_bridge
python itasca_mcp_bridge.start(mode="console")
```

```text
<engine>_console.exe start_bridge.dat
```

你可以自己这样启动，也可以让智能体来，例如：

```text
用无头方式启动 PFC3D：用一个 data file 启动它的 console 版本，
data file 里以 console 模式启动 itasca-mcp-bridge。
```

## 看图

console 版本不渲染 plot，`plot export` 也不会写出文件。要让智能体看模型时，让它用模型数据自己画图，比如用 matplotlib。

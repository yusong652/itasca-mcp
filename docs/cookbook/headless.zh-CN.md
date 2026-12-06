# 不开 GUI 运行引擎

[English](headless.md) | [简体中文](headless.zh-CN.md)

每个引擎在 GUI 版本旁边都装有一个 console 版本（`*_console.exe`），bridge 在里面同样能运行。这样智能体可以自己把引擎启动起来，不需要有人在电脑前。适合这些情况：

- 机器没有桌面：服务器、容器、远程作业
- 无人值守的运行，比如夜里跑的批量任务
- 工作中引擎容易崩：智能体可以自己把它重新启动，而 GUI 崩了要等你来处理

bridge 需要已经装进引擎的 Python 里，和首次配置时一样。

## 1. 让智能体用无头方式启动引擎

例如：

```text
用无头方式启动 PFC3D：用一个 data file 启动它的 console 版本，
data file 里以 console 模式启动 itasca-mcp-bridge，然后通过 itasca-mcp 工作。
```

data file 只有两行：

```text
python import itasca_mcp_bridge
python itasca_mcp_bridge.start(mode="console")
```

console 版本把它作为启动参数，即 `<engine>_console.exe start_bridge.dat`。你自己也可以这样启动。`start()` 不会返回：从这一刻起，这个 console 会话就是 bridge。

## 2. 照常工作

智能体用的还是那几个工具：运行代码、把长时仿真作为后台任务提交、在任务运行中读取状态、中断任务、保存模型。

## 3. 图片从数据里画

console 版本不渲染 plot：plot 命令会被接受，但什么都不会画出来，`plot export` 也不会写出文件。需要让智能体看模型的时候，让它用模型数据自己画图（比如用 matplotlib），再读取它保存的图片。任务运行中也可以这样做，所以智能体能在长时仿真过程中查看模型。

## 验证

在那台机器上用浏览器打开 `http://localhost:9001/health`：

```json
{"status": "success", "version": "0.6.18", "runtime_mode": "console"}
```

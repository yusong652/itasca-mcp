# 从已有项目开始

[English](existing-project.md) | [简体中文](existing-project.zh-CN.md)

引擎里打开的是哪个项目，智能体就在哪个项目里工作：可以是手头已有的项目，data file 和存档都在；也可以是新建的项目。

## 1. 先打开项目，再启动 bridge

在 GUI 里用 File → Open 打开 `.prj` 文件，然后在引擎的 IPython 控制台里：

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()
```

用 console 版的话，在终端里进入项目目录，再启动 `*_console.exe`：见[不开 GUI 运行引擎](headless.zh-CN.md)。

## 2. 把智能体的工作目录也设成项目所在的文件夹

推荐这样做，智能体就能看到你已有的文件。

## 3. 直接说你要做什么

例如：

```text
恢复 sample.sav，然后把 compress.p3dat 作为后台任务运行。
```

这样智能体就能在你之前的项目里继续工作了，下一次也是这样启动。

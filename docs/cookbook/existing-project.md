# Start from an existing project

[English](existing-project.md) | [简体中文](existing-project.zh-CN.md)

The agent works in the project the engine has open: one you already have, with its data files and save files, or a new one.

## 1. Open the project, then start the bridge

In the GUI, open the `.prj` file with File → Open, then in the engine's IPython console:

```python
import itasca_mcp_bridge
itasca_mcp_bridge.start()
```

With a console build, go to the project folder in a terminal and start `*_console.exe` there: see [Run an engine without the GUI](headless.md).

## 2. Set the agent's workspace to the project folder too

This is recommended: the agent then sees the files you already have.

## 3. Ask for what you want

For example:

```text
Restore sample.sav and run compress.p3dat as a background task.
```

The agent now carries on in the project you already had. Start the same way next time.

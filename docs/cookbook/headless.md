# Run an engine without the GUI

[English](headless.md) | [简体中文](headless.zh-CN.md)

Each engine installs a console build (`*_console.exe`) next to the GUI one, and the bridge runs in it too, so the agent can start the engine by itself. Use it when:

- the machine has no desktop: a server, a container, a remote job
- the task is unattended, such as an overnight batch
- the engine is likely to crash: the agent starts it again by itself

The bridge has to be installed in the engine's Python already, as in first-time setup.

## Start it

Start the console build with a two-line data file:

```text
python import itasca_mcp_bridge
python itasca_mcp_bridge.start(mode="console")
```

```text
<engine>_console.exe start_bridge.dat
```

You can do this yourself, or leave it to the agent, for example:

```text
Start PFC3D headless: launch its console build with a data file that starts
itasca-mcp-bridge in console mode.
```

## Pictures

A console build renders no plots, and `plot export` writes no file. When the agent should look at the model, ask it to draw the picture from the model's data, for example with matplotlib.

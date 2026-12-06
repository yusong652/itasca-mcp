# Run an engine without the GUI

[English](headless.md) | [简体中文](headless.zh-CN.md)

Each engine installs a console build (`*_console.exe`) next to the GUI one, and the bridge runs in it too. The agent can then start the engine by itself, with nobody at the keyboard. Use it when:

- the machine has no desktop: a server, a container, a remote job
- the run is unattended, such as an overnight batch
- the engine is likely to crash during the work: the agent starts it again by itself, where a crashed GUI waits for you

The bridge has to be installed in the engine's Python already, as in first-time setup.

## 1. Tell the agent to start the engine headless

For example:

```text
Start PFC3D headless: launch its console build with a data file that starts
itasca-mcp-bridge in console mode, then work through itasca-mcp.
```

The data file is two lines:

```text
python import itasca_mcp_bridge
python itasca_mcp_bridge.start(mode="console")
```

The console build takes it as its argument, as in `<engine>_console.exe start_bridge.dat`. You can launch it the same way yourself. `start()` does not return: from then on the console session is the bridge.

## 2. Work as usual

The agent uses the same tools: it runs code, submits long simulations as background tasks, reads the state while a task runs, interrupts it, and saves the model.

## 3. Pictures come from the data

A console build renders no plots: plot commands are accepted, but nothing is drawn and `plot export` writes no file. When the agent should look at the model, ask it to draw the picture from the model's data, for example with matplotlib, and to read the image it saved. This also works while a task is running, so the agent can watch a long simulation.

## Check

Open `http://localhost:9001/health` in a browser on that machine:

```json
{"status": "success", "version": "0.6.18", "runtime_mode": "console"}
```

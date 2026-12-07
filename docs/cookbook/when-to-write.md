# When to write a file

[English](when-to-write.md) | [简体中文](when-to-write.zh-CN.md)

The agent has access to the simulation's memory. While a simulation is running, the quantities the agent wants to read therefore do not all have to be written to a file.

What needs writing is the data you know, when the script is written, that you will use after the task is over:

- **Curves.** A quantity that changes over time has to be recorded as the task goes.
- **Data for visualization.** When the model is to be visualized later, save arrays such as ball positions at intervals as numpy data files (`.npy` / `.npz`).

To keep a state that can be restored, see [When to save the model](when-to-save.md); to keep the course of the simulation, see [When to print](when-to-print.md).

# When to save the model and when to write data

[English](save-and-write.md) | [简体中文](save-and-write.zh-CN.md)

The agent has access to the simulation's memory. While a simulation is running, the model states and quantities the agent wants to read therefore do not all have to be saved to disk with `model save` or written to a file.

What needs saving or writing is what you know, when the script is written, that you will need after the task is over:

- **Curves.** A quantity that changes over time has to be recorded as the task goes.
- **Data for visualization.** When the model is to be visualized later, save arrays such as ball positions at intervals as numpy data files (`.npy` / `.npz`).
- **Important checkpoints.** A state you will restore, such as a consolidated sample that is then loaded along different paths.
- **Periodic checkpoints.** What you will want to investigate or read later cannot be known in advance, so save the full state at intervals. A save takes disk space and costs I/O time during the task, so not at every stage.

# When to save the model

[English](when-to-save.md) | [简体中文](when-to-save.zh-CN.md)

The agent has access to the simulation's memory. While a simulation is running, the model states the agent wants to read therefore do not all have to be saved to disk with `model save`.

What needs saving is a state you know, when the script is written, that you will restore later:

- **Important checkpoints.** A state you will restore, such as a consolidated sample that is then loaded along different paths.
- **Periodic checkpoints.** What you will want to investigate or read later cannot be known in advance, so save the full state at intervals. A save takes disk space and costs I/O time during the task, so not at every stage.

To keep data, see [When to write a file](when-to-write.md); to keep the course of the simulation, see [When to print](when-to-print.md).

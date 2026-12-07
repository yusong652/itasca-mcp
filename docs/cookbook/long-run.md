# Follow a long simulation and change it midway

[English](long-run.md) | [简体中文](long-run.zh-CN.md)

A simulation that takes minutes, hours or even days runs as a background task. You can ask about the model at any point, and stop the task to change something without losing the model.

## 1. Ask about the model while it runs (what is in memory and the script does not save or print)

For example:

```text
What is the contact force on the bottom wall right now?
```

```text
Which zone has moved the most so far?
```

The agent queries the engine directly, and the task keeps running.

## 2. Stop, change, continue

```text
Stop it, raise the damping ratio to 0.7 and continue.
```

The engine keeps the model as it is when the task stops, so the new task carries on from the current cycle, not from the start. The script therefore does not need to write a `.sav` checkpoint at every stage just to be able to continue (especially useful when you are testing). For the states that are worth saving, see [When to save the model and when to write data](save-and-write.md).

For a task that takes several hours, see [Let the agent wait for a long simulation](wait-for-task.md).

# Follow a long simulation and change it midway

[English](long-run.md) | [简体中文](long-run.zh-CN.md)

A simulation that takes minutes or hours runs as a background task: the agent hands the script to the engine and is free again while it runs. You can ask about the run at any point, and stop it to change something without losing the model.

## 1. Ask for a background task that reports progress

For example:

```text
Run the settling as a background task. Split the cycling into stages and print
one line per stage with the cycle count and the largest ball speed.
```

The progress lines are what the agent reads when it checks on the task, so ask for the numbers you would watch yourself:

```text
STAGE 1/40  cycle 20000  max ball speed 3.647e-02 m/s
```

## 2. Ask about the model while it runs

The question does not have to be about anything the script prints. For example:

```text
What is the contact force on the bottom wall right now?
```

```text
Which zone has moved the most so far?
```

The agent queries the engine directly. A running task does not block these queries, and they do not stop it.

## 3. Stop, change, continue

```text
Stop it, raise the damping ratio to 0.7 and continue.
```

The agent interrupts the task. The engine keeps the model as it is at that moment, so the change is made on that state and a new task carries on from the current cycle, not from the start.

Because the interrupted state stays in the engine, the script does not need to write a `.sav` checkpoint at every stage just to be able to continue, which saves disk writes and space. Save the states you want to keep after the engine is closed.

## Check

Ask the agent to list the tasks. It shows the interrupted one and the one that continued:

```text
af320a  completed    continue settling with more damping
bd5afa  interrupted  settle 400 balls in 40 stages
```

For a run of several hours, see [Let the agent wait for a long simulation](wait-for-task.md).

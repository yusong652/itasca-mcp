# Let the agent wait for a long simulation

[English](wait-for-task.md) | [简体中文](wait-for-task.zh-CN.md)

Every look at a running task costs the agent a turn. For a task that takes hours, tell the agent to wait in the background instead of polling with `itasca_check_task_status` alone. This needs an agent that can run a command in the background and is called back when it ends.

## Wake on a timer

```text
This task takes about six hours. Do not check it in a loop: start a background
timer and monitor the task's status once an hour.
```

The agent can work out for itself how long the task takes and how often to check: see [Estimate the run time from the task status](estimate-time.md).

## Wake on a condition

```text
Have the script append a row to progress.csv after every stage, and mark the
row done once the axial strain reaches 5%. Then wait in the background until
that row appears.
```

The wait is on a file the script writes itself (see [When to write a file](when-to-write.md)).

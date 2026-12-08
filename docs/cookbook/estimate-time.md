# Estimate the run time from the task status

[English](estimate-time.md) | [简体中文](estimate-time.zh-CN.md)

Every call to `itasca_check_task_status` returns how long the task has been running and its latest output. If the script prints its progress, one check is enough for the agent to estimate how long the whole task takes.

Take a task that compresses a sample to 5% axial strain. 45 seconds in, the last line of its output is `axial strain 1.46%`, so the whole task should take about 45 × 5 ÷ 1.46 ≈ 154 seconds. It took 151.

So have the script print its progress after every stage (see [When to print](when-to-print.md)), and have the agent report an estimated finish time once the task is under way:

```text
Once it is running, tell me roughly when it will reach 5% axial strain.
```

An early estimate is rougher: 22 seconds in, the same task was estimated at 163 seconds. The longer it has run, the better the estimate.

With an estimate, the agent can plan how often to check: see [Let the agent wait for a long simulation](wait-for-task.md).

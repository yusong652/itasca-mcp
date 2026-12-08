# Submit several tasks and let them queue

[English](queue-tasks.md) | [简体中文](queue-tasks.zh-CN.md)

An engine runs one task at a time. A task submitted while another is running waits in a queue, and the tasks run one after another in the order they were submitted. The agent does not have to wait for one to end before it submits the next.

This suits a set of independent cases, such as one sample with different friction coefficients:

```text
Take friction coefficients 0.2, 0.5 and 0.8. Write one script for each, all
starting from sample.sav, and submit them all at once.
```

- **Each script starts from its own starting point.** A task further down the queue takes over the model the task before it left, so each script begins by restoring the save file it needs (see [When to save the model](when-to-save.md)).
- **When a task fails or is interrupted, the tasks after it still run.**

A queue runs the cases one after another in one engine. To run them at the same time, start several engines: see [Run several engines at once](multiple-engines.md).

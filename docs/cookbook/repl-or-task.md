# REPL or task

[English](repl-or-task.md) | [简体中文](repl-or-task.zh-CN.md)

The agent has two ways to run code in the engine. They differ in two things: whether the agent waits for the code to finish, and how long the code can run.

- **REPL (`itasca_execute_code`).** Synchronous: the agent waits for the code to finish and gets its output at once, for up to 20 seconds. It can be used while a task (submitted with `itasca_execute_task`) is running.
- **Task (`itasca_execute_task`).** Asynchronous: the agent submits a script and the call returns at once, while the script runs in the background for minutes, hours or even days. The agent then follows its progress and reads its output, and can interrupt it.

So work that needs cycling goes into a script and is submitted as a task; what the agent wants to look up or change while it runs goes through the REPL.

A task also enters the task history: see [Carry on in a new session](new-session.md).

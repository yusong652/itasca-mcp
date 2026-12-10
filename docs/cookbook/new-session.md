# Carry on in a new session

[English](new-session.md) | [简体中文](new-session.zh-CN.md)

The engine and the agent are separate processes. When a session ends the engine keeps running with the model in its memory, and the task history is kept in the engine's working directory.

So an agent in a new session, or a different agent, can learn from the engine what was done before:

- **`itasca_list_tasks`** lists the tasks that were run: the description, script, status and times of each.
- **`itasca_check_task_status`** reads a task's output: what its script printed and what the engine commands reported.
- **The model itself** can be queried directly, as it is now.

An agent's own summary and memory of earlier sessions carry much of this too; the task history is the source of truth on the engine's side. For what to print so that a task can be retraced, see [When to print](when-to-print.md); for keeping the script a task ran, see [When to copy the script](when-to-copy.md).

# Check the engine's state before starting

[English](initial-check.md) | [简体中文](initial-check.zh-CN.md)

The engine may already hold something: a model left by an earlier session, a task that is still running, or a save file you restored yourself in the GUI.

So have the agent check before it does anything, and decide whether the scene is clean:

- **`itasca_list_tasks`** shows whether a task is running and which ones were run before.
- **`itasca_check_task_status`** reads the output of the latest tasks, to see how far they got.
- **`itasca_execute_code`** queries the model directly: how many balls or zones it has, and how many cycles it has run.

Together with what you asked for in the conversation, this tells the agent whether to start right away, carry on from what is there, or save it first and then clear it.

Check both the task history and the model. An empty task history does not mean an empty model: you may have restored a save file by hand. After the engine restarts it is the other way round: the task history is still there and the model is gone.

To carry on from earlier work, see [Carry on in a new session](new-session.md).

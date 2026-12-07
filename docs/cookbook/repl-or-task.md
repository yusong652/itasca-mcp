# REPL or task

[English](repl-or-task.md) | [简体中文](repl-or-task.zh-CN.md)

The agent has two tools for running code in the engine.

## `itasca_execute_code`: the REPL

Runs a piece of code, waits for it to finish and returns its output at once. It is for what takes seconds, 20 at most: looking up the state of the model, making a small change. It can be used while a task (submitted with `itasca_execute_task`) is running.

## `itasca_execute_task`: a task

Submits a script and returns at once; the script runs in the background. It is for what takes long: cycling for minutes, hours or even days. The agent then follows its progress, reads its output, and can interrupt it.

A task also enters the task history: see [Carry on in a new session](new-session.md).

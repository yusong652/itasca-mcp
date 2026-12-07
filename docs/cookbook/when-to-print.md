# When to print

[English](when-to-print.md) | [简体中文](when-to-print.zh-CN.md)

What a script prints goes into the task's output, which can still be read after the task ends. Each task keeps its own output: running the script again does not overwrite the earlier one, as it does a file written to the same path.

So to retrace the whole course of a task afterwards, print what each stage did and the key quantities at that point. The output of engine commands is recorded there already and does not need printing again.

To keep a state that can be restored, see [When to save the model](when-to-save.md); to keep data, see [When to write a file](when-to-write.md).

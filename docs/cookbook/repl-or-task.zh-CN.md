# 用 REPL 还是提交任务

[English](repl-or-task.md) | [简体中文](repl-or-task.zh-CN.md)

智能体有两个在引擎里执行代码的工具。

## `itasca_execute_code`：REPL

执行一段代码，等它跑完，当场返回输出。用于几秒内能做完的事，最长 20 秒：查询模型的状态，做小的改动。任务（由 `itasca_execute_task` 提交）运行期间也能用。

## `itasca_execute_task`：任务

提交一个脚本，立刻返回，脚本在后台运行。用于要跑很久的事：几分钟、几小时甚至几天的循环计算。之后智能体查看进度、读输出，也可以中断它。

任务还会进入任务历史，见[在新会话里接着做](new-session.zh-CN.md)。

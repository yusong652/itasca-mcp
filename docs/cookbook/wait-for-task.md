# Let the agent wait for a long simulation

[English](wait-for-task.md) | [简体中文](wait-for-task.zh-CN.md)

Every look at a running task costs the agent a turn, and `itasca_check_task_status` waits 20 seconds at most, a limit that fits the request timeouts of most agent clients. For a run of hours, tell the agent how to wait instead of letting it check in a loop.

Both ways below use the agent's own tools. They need an agent that can run a shell command in the background and is called back when it ends, as Claude Code does.

## Wake on a timer

```text
This run takes about six hours. Do not check it in a loop: start a background
timer, look at the task once an hour, and tell me if the ball speed stops falling.
```

The agent starts a background command that sleeps for the interval. When it returns, the agent is called back, checks the task once and sets the next timer.

## Wake on a condition

```text
Have the script append a row to progress.csv after every stage: stage, cycle,
largest ball speed, and a status that reads settled once the speed is below
2e-3 m/s. Then wait in the background until a row says settled, for eight
hours at most.
```

The file then grows one row per stage:

```text
stage,cycle,max_ball_speed,status
1,20000,3.647e-02,running
2,40000,4.156e-03,running
3,60000,1.969e-03,settled
```

The agent's background command is a loop like this one, and the agent picks up when it returns:

```bash
until grep -q "settled" progress.csv; do sleep 60; done
```

Two details make this reliable:

- **Wait on a file the script writes itself.** It is on disk the moment the script writes it. The task's output is kept by the bridge and is read through `itasca_check_task_status`.
- **Give the wait a time limit.** It brings the agent back when a run fails before it writes that row.

If the engine runs on another machine, the agent's shell does not see that file. It can ask the bridge in the same kind of loop: see [Let the agent call the bridge over HTTP](bridge-http.md).

## Check

Ask the agent what it is waiting on. It names a background command, and it takes no turns until that command returns.

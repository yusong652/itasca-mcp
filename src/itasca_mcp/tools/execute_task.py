"""Itasca task execution tool backed by itasca-mcp-bridge."""

from typing import Any

from fastmcp import FastMCP

from itasca_mcp.bridge import get_bridge_client
from itasca_mcp.bridge.context import with_context
from itasca_mcp.contracts import build_ok
from itasca_mcp.formatting import build_bridge_error, build_operation_error
from itasca_mcp.utils import ScriptPath, TaskDescription

# What a bridge older than 0.6.20 answers when the request carries no
# task_id: it expected the client to mint one.
_BRIDGE_TOO_OLD_MESSAGE = "task_id required"
_BRIDGE_TOO_OLD_ACTION = (
    "This bridge is older than this server expects. Restart it in the engine "
    "(itasca_mcp_bridge.start() upgrades it first), then retry"
)


def register(mcp: FastMCP) -> None:
    """Register itasca_execute_task tool."""

    @mcp.tool()
    @with_context
    async def itasca_execute_task(
        entry_script: ScriptPath,
        description: TaskDescription,
    ) -> dict[str, Any]:
        """Submit a Python script file for asynchronous execution in the Itasca engine.

        Returns a task_id immediately; the script runs in the background
        whether or not it is checked, and its output stays readable after
        it ends. However the task ends (completed, failed or
        interrupted), the engine state stays as the script left it.
        Companion tools manage the lifecycle:
        - itasca_check_task_status: read output, progress, and final status
        - itasca_interrupt_task: cancel a running task
        - itasca_list_tasks: browse task history
        For synchronous, inline execution, use itasca_execute_code instead.

        While the task is cycling, itasca_execute_code shares the same
        __main__ namespace in the engine's main thread, so you can
        inspect or modify simulation state live — probe progress, tune
        parameters mid-run, swap callbacks, or trigger early termination
        via a sentinel variable. Submit with reasonable starting values
        and refine as the task runs.

        Console output from itasca.command() inside the script (table
        dumps, list output, command summaries) is captured into the task
        log alongside Python prints, visible through
        itasca_check_task_status.

        Script-writing rules:
        - Multi-line itasca.command(\"\"\"...\"\"\") batches are normalized
          to one engine call per command, keeping the task interruptible
          mid-batch. Normalization recognizes itasca.command through its
          import name; call it through that name directly — rebinding
          via intermediate variables (`_it = itasca`) bypasses it and
          logs a bridge warning.
        - A FISH definition block (`fish define` / `fish operator` /
          legacy bare `define`) goes whole, through its `end`, in ONE
          itasca.command() string; a command that opens a block without
          closing it is rejected with an error.
        - `program call '<file>'` (a data file) is supported: the
          bridge runs the file inline, one command per engine call,
          so the bridge stays reachable, the task stays
          interruptible, and the file's output lands in the task log
          command by command.
        """
        try:
            client = await get_bridge_client()
            response = await client.execute_task(
                script_path=entry_script,
                description=description,
            )
        except Exception as exc:
            return build_bridge_error(exc)

        status = response.get("status", "unknown")
        message = response.get("message", "")

        if status != "pending":
            return build_operation_error(
                status or "submission_failed",
                message or "Task submission rejected by bridge",
                action=_BRIDGE_TOO_OLD_ACTION
                if message == _BRIDGE_TOO_OLD_MESSAGE
                else "Check script path and bridge logs, then retry",
            )

        # The bridge assigns the task_id and returns it with the submission.
        return build_ok(
            {
                "task_id": response["data"]["task_id"],
                "entry_script": entry_script,
                "description": description,
                "task_status": "pending",
                "message": message or "submitted",
            }
        )

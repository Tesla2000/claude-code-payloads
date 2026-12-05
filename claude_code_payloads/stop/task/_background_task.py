from typing import Union

from claude_code_payloads.stop.task._cloud_session_task import CloudSessionTask
from claude_code_payloads.stop.task._mcp_task import McpTask
from claude_code_payloads.stop.task._monitor_task import MonitorTask
from claude_code_payloads.stop.task._shell_task import ShellTask
from claude_code_payloads.stop.task._subagent_task import SubagentTask
from claude_code_payloads.stop.task._teammate_task import TeammateTask
from claude_code_payloads.stop.task._workflow_task import WorkflowTask

BackgroundTask = Union[
    ShellTask,
    SubagentTask,
    MonitorTask,
    WorkflowTask,
    TeammateTask,
    CloudSessionTask,
    McpTask,
]

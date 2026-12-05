from typing import Literal, Optional

from claude_code_payloads.stop.task._task import Task
from claude_code_payloads.stop.task._task_type import TaskType


class McpTask(Task):
    type: Literal[TaskType.MCP_TASK]
    server: Optional[str]
    tool: Optional[str]

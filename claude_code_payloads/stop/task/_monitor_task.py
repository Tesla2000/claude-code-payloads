from typing import Literal, Optional

from claude_code_payloads.stop.task._task import Task
from claude_code_payloads.stop.task._task_type import TaskType


class MonitorTask(Task):
    type: Literal[TaskType.MONITOR]
    command: Optional[str]
    server: Optional[str] = None
    tool: Optional[str] = None

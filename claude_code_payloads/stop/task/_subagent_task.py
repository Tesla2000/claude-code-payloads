from typing import Literal, Optional

from claude_code_payloads.stop.task._task import Task
from claude_code_payloads.stop.task._task_type import TaskType


class SubagentTask(Task):
    type: Literal[TaskType.SUBAGENT]
    agent_type: Optional[str]

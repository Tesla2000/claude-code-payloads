from typing import Literal, Optional

from claude_code_payloads.stop.task._task import Task
from claude_code_payloads.stop.task._task_type import TaskType


class WorkflowTask(Task):
    type: Literal[TaskType.WORKFLOW]
    name: Optional[str]

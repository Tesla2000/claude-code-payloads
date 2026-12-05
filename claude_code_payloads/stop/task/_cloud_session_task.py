from typing import Literal

from claude_code_payloads.stop.task._task import Task
from claude_code_payloads.stop.task._task_type import TaskType


class CloudSessionTask(Task):
    type: Literal[TaskType.CLOUD_SESSION]

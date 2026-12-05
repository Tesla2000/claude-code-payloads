from enum import Enum


class TaskType(str, Enum):
    SHELL = "shell"
    SUBAGENT = "subagent"
    MONITOR = "monitor"
    WORKFLOW = "workflow"
    TEAMMATE = "teammate"
    CLOUD_SESSION = "cloud session"
    MCP_TASK = "MCP task"

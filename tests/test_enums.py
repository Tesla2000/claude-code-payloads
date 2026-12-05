from claude_code_payloads import HookEventName, ToolName
from claude_code_payloads.stop.task import TaskType


class TestHookEventName:
    @staticmethod
    def test_values_match_claude_hook_names() -> None:
        assert HookEventName.PRE_TOOL_USE == "PreToolUse"
        assert HookEventName.POST_TOOL_USE == "PostToolUse"
        assert HookEventName.STOP == "Stop"
        assert HookEventName.NOTIFICATION == "Notification"
        assert HookEventName.USER_PROMPT_SUBMIT == "UserPromptSubmit"


class TestToolName:
    @staticmethod
    def test_values_match_claude_tool_names() -> None:
        assert ToolName.EDIT == "Edit"
        assert ToolName.WRITE == "Write"
        assert ToolName.MULTI_EDIT == "MultiEdit"
        assert ToolName.NOTEBOOK_EDIT == "NotebookEdit"
        assert ToolName.ASK_USER_QUESTION == "AskUserQuestion"
        assert ToolName.EXIT_PLAN_MODE == "ExitPlanMode"


class TestTaskType:
    @staticmethod
    def test_values_match_claude_task_types() -> None:
        assert TaskType.SHELL == "shell"
        assert TaskType.SUBAGENT == "subagent"
        assert TaskType.MONITOR == "monitor"
        assert TaskType.WORKFLOW == "workflow"
        assert TaskType.TEAMMATE == "teammate"
        assert TaskType.CLOUD_SESSION == "cloud session"
        assert TaskType.MCP_TASK == "MCP task"

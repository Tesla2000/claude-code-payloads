import pytest
from pydantic import TypeAdapter, ValidationError

from claude_code_payloads.stop import StopPayload
from claude_code_payloads.stop.task import (
    BackgroundTask,
    CloudSessionTask,
    McpTask,
    MonitorTask,
    ShellTask,
    SubagentTask,
    Task,
    TeammateTask,
    WorkflowTask,
)
from tests.samples import STOP_PAYLOAD

TASK_ADAPTER: TypeAdapter[BackgroundTask] = TypeAdapter(BackgroundTask)

BASE_TASK = {"id": "task-1", "status": "running", "description": None}


class TestStopPayload:
    @staticmethod
    def test_parses_background_tasks() -> None:
        payload = StopPayload.model_validate(STOP_PAYLOAD)
        assert not payload.stop_hook_active
        assert payload.last_assistant_message == "Done."
        assert payload.session_crons == ()
        assert isinstance(payload.background_tasks[0], ShellTask)
        assert payload.background_tasks[0].command == "make"

    @staticmethod
    def test_rejects_undeclared_field() -> None:
        with pytest.raises(ValidationError):
            StopPayload.model_validate({**STOP_PAYLOAD, "unexpected": 1})


class TestBackgroundTaskUnion:
    @staticmethod
    def test_shell_task() -> None:
        task = TASK_ADAPTER.validate_python(
            {**BASE_TASK, "type": "shell", "command": "ls"}
        )
        assert isinstance(task, ShellTask)
        assert task.command == "ls"

    @staticmethod
    def test_subagent_task() -> None:
        task = TASK_ADAPTER.validate_python(
            {**BASE_TASK, "type": "subagent", "agent_type": "Explore"}
        )
        assert isinstance(task, SubagentTask)
        assert task.agent_type == "Explore"

    @staticmethod
    def test_monitor_task() -> None:
        task = TASK_ADAPTER.validate_python(
            {
                **BASE_TASK,
                "type": "monitor",
                "command": "tail -f log",
                "server": None,
                "tool": None,
            }
        )
        assert isinstance(task, MonitorTask)
        assert task.command == "tail -f log"

    @staticmethod
    def test_workflow_task() -> None:
        task = TASK_ADAPTER.validate_python(
            {**BASE_TASK, "type": "workflow", "name": "review"}
        )
        assert isinstance(task, WorkflowTask)
        assert task.name == "review"

    @staticmethod
    def test_teammate_task() -> None:
        task = TASK_ADAPTER.validate_python({**BASE_TASK, "type": "teammate"})
        assert isinstance(task, TeammateTask)

    @staticmethod
    def test_cloud_session_task() -> None:
        task = TASK_ADAPTER.validate_python(
            {**BASE_TASK, "type": "cloud session"}
        )
        assert isinstance(task, CloudSessionTask)

    @staticmethod
    def test_mcp_task() -> None:
        task = TASK_ADAPTER.validate_python(
            {**BASE_TASK, "type": "MCP task", "server": "s", "tool": "t"}
        )
        assert isinstance(task, McpTask)
        assert task.server == "s"
        assert task.tool == "t"

    @staticmethod
    def test_unknown_type_is_rejected() -> None:
        with pytest.raises(ValidationError):
            TASK_ADAPTER.validate_python({**BASE_TASK, "type": "unknown"})

    @staticmethod
    def test_base_task_keeps_its_fields() -> None:
        task = Task.model_validate(BASE_TASK)
        assert task.id == "task-1"
        assert task.status == "running"
        assert task.description is None

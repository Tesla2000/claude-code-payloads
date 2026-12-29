from pydantic import TypeAdapter

from claude_code_payloads.stop.task import BackgroundTask, MonitorTask

TASK_ADAPTER: TypeAdapter[BackgroundTask] = TypeAdapter(BackgroundTask)


class TestMonitorTask:
    @staticmethod
    def test_parses_monitor_task_without_server_and_tool() -> None:
        task = TASK_ADAPTER.validate_python(
            {
                "id": "bdj23wm2j",
                "status": "running",
                "description": "PR checks",
                "type": "monitor",
                "command": "until ! gh pr checks 51",
            }
        )
        assert isinstance(task, MonitorTask)
        assert task.command == "until ! gh pr checks 51"
        assert task.server is None
        assert task.tool is None

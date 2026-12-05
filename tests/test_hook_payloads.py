import pytest
from pydantic import ValidationError

from claude_code_payloads.exit_plan_mode import (
    ExitPlanModePayload,
)
from claude_code_payloads.notification import (
    NotificationPayload,
)
from claude_code_payloads.prompt import PromptPayload
from tests.samples import (
    EXIT_PLAN_MODE_PAYLOAD,
    NOTIFICATION_PAYLOAD,
    PROMPT_PAYLOAD,
)

DURATION_MS = 42


class TestPromptPayload:
    @staticmethod
    def test_parses_prompt() -> None:
        payload = PromptPayload.model_validate(PROMPT_PAYLOAD)
        assert payload.prompt == "add tests"
        assert payload.session_title is None
        assert payload.session_id == "session-1"

    @staticmethod
    def test_rejects_wrong_event_name() -> None:
        with pytest.raises(ValidationError):
            PromptPayload.model_validate(
                {**PROMPT_PAYLOAD, "hook_event_name": "Stop"}
            )


class TestNotificationPayload:
    @staticmethod
    def test_parses_notification() -> None:
        payload = NotificationPayload.model_validate(NOTIFICATION_PAYLOAD)
        assert payload.message == "Claude needs your permission"
        assert payload.notification_type == "permission_prompt"

    @staticmethod
    def test_rejects_missing_message() -> None:
        data = {
            key: value
            for key, value in NOTIFICATION_PAYLOAD.items()
            if key != "message"
        }
        with pytest.raises(ValidationError):
            NotificationPayload.model_validate(data)


class TestExitPlanModePayload:
    @staticmethod
    def test_parses_tool_response() -> None:
        payload = ExitPlanModePayload.model_validate(EXIT_PLAN_MODE_PAYLOAD)
        assert payload.tool_response.plan == "1. do it"
        assert not payload.tool_response.is_agent
        assert (
            payload.tool_response.file_path
            == "/home/dev/.claude/plans/plan.md"
        )
        assert payload.duration_ms == DURATION_MS
        assert payload.effort.level == "medium"

    @staticmethod
    def test_rejects_tool_input_with_fields() -> None:
        with pytest.raises(ValidationError):
            ExitPlanModePayload.model_validate(
                {**EXIT_PLAN_MODE_PAYLOAD, "tool_input": {"plan": "x"}}
            )

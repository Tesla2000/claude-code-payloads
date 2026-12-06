import pytest
from pydantic import TypeAdapter

from claude_code_payloads import Payload
from claude_code_payloads.ask_user_question import (
    AskUserQuestionPayload,
)
from claude_code_payloads.edit import EditPayload
from claude_code_payloads.exit_plan_mode import (
    ExitPlanModePayload,
)
from claude_code_payloads.multi_edit import (
    MultiEditPayload,
)
from claude_code_payloads.notebook_edit import (
    NotebookEditPayload,
)
from claude_code_payloads.notification import (
    NotificationPayload,
)
from claude_code_payloads.prompt import PromptPayload
from claude_code_payloads.stop import StopPayload
from claude_code_payloads.write import WritePayload
from tests.samples import (
    ASK_USER_QUESTION_PAYLOAD,
    EDIT_PAYLOAD,
    EXIT_PLAN_MODE_PAYLOAD,
    MULTI_EDIT_PAYLOAD,
    NOTEBOOK_EDIT_PAYLOAD,
    NOTIFICATION_PAYLOAD,
    PROMPT_PAYLOAD,
    STOP_PAYLOAD,
    WRITE_PAYLOAD,
)

PAYLOAD_ADAPTER: TypeAdapter[Payload] = TypeAdapter(Payload)

CONDITIONAL_FIELDS = frozenset(
    {"prompt_id", "scratchpad_dir", "session_title", "effort"}
)

ROUTING_CASES = (
    (EDIT_PAYLOAD, EditPayload),
    (WRITE_PAYLOAD, WritePayload),
    (MULTI_EDIT_PAYLOAD, MultiEditPayload),
    (NOTEBOOK_EDIT_PAYLOAD, NotebookEditPayload),
    (ASK_USER_QUESTION_PAYLOAD, AskUserQuestionPayload),
    (EXIT_PLAN_MODE_PAYLOAD, ExitPlanModePayload),
    (NOTIFICATION_PAYLOAD, NotificationPayload),
    (PROMPT_PAYLOAD, PromptPayload),
    (STOP_PAYLOAD, StopPayload),
)


class TestPayloadUnion:
    @staticmethod
    @pytest.mark.parametrize(("data", "expected"), ROUTING_CASES)
    def test_routes_each_captured_event_to_its_model(
        data: dict[str, object], expected: type
    ) -> None:
        assert isinstance(PAYLOAD_ADAPTER.validate_python(data), expected)

    @staticmethod
    @pytest.mark.parametrize(("data", "expected"), ROUTING_CASES)
    def test_accepts_events_without_conditional_fields(
        data: dict[str, object], expected: type
    ) -> None:
        trimmed = {
            key: value
            for key, value in data.items()
            if key not in CONDITIONAL_FIELDS
        }
        assert isinstance(PAYLOAD_ADAPTER.validate_python(trimmed), expected)

    @staticmethod
    @pytest.mark.parametrize(("data", "expected"), ROUTING_CASES)
    def test_accepts_events_from_a_subagent(
        data: dict[str, object], expected: type
    ) -> None:
        subagent = {**data, "agent_id": "agent-1", "agent_type": "Explore"}
        assert isinstance(PAYLOAD_ADAPTER.validate_python(subagent), expected)

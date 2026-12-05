import pytest
from pydantic import ValidationError

from claude_code_payloads.ask_user_question import (
    AskUserQuestionPayload,
)
from claude_code_payloads.edit import EditPayload
from claude_code_payloads.multi_edit import (
    MultiEditPayload,
)
from claude_code_payloads.notebook_edit import (
    NotebookEditPayload,
)
from claude_code_payloads.write import WritePayload
from tests.samples import (
    ASK_USER_QUESTION_PAYLOAD,
    EDIT_PAYLOAD,
    MULTI_EDIT_PAYLOAD,
    NOTEBOOK_EDIT_PAYLOAD,
    WRITE_PAYLOAD,
)

EDIT_COUNT = 2


class TestEditPayload:
    @staticmethod
    def test_parses_edit_input() -> None:
        payload = EditPayload.model_validate(EDIT_PAYLOAD)
        assert payload.tool_input.file_path == "/workspace/a.py"
        assert payload.tool_input.old_string == "x = 1"
        assert payload.tool_input.new_string == "x = 2"
        assert not payload.tool_input.replace_all
        assert payload.effort.level == "high"

    @staticmethod
    def test_rejects_other_tool_name() -> None:
        with pytest.raises(ValidationError):
            EditPayload.model_validate({**EDIT_PAYLOAD, "tool_name": "Write"})


class TestWritePayload:
    @staticmethod
    def test_parses_write_input() -> None:
        payload = WritePayload.model_validate(WRITE_PAYLOAD)
        assert payload.tool_input.file_path == "/workspace/b.py"
        assert payload.tool_input.content == "print(1)"


class TestMultiEditPayload:
    @staticmethod
    def test_parses_every_replacement() -> None:
        payload = MultiEditPayload.model_validate(MULTI_EDIT_PAYLOAD)
        assert payload.tool_input.file_path == "/workspace/c.py"
        assert len(payload.tool_input.edits) == EDIT_COUNT
        assert payload.tool_input.edits[0].replace_all
        assert payload.tool_input.edits[1].new_string == "d"


class TestNotebookEditPayload:
    @staticmethod
    def test_parses_notebook_input() -> None:
        payload = NotebookEditPayload.model_validate(NOTEBOOK_EDIT_PAYLOAD)
        assert payload.tool_input.notebook_path == "/workspace/n.ipynb"
        assert payload.tool_input.cell_id == "cell-1"
        assert payload.tool_input.edit_mode == "replace"

    @staticmethod
    def test_optional_fields_accept_null() -> None:
        payload = NotebookEditPayload.model_validate(
            {
                **NOTEBOOK_EDIT_PAYLOAD,
                "tool_input": {
                    "notebook_path": "/workspace/n.ipynb",
                    "new_source": None,
                    "cell_id": None,
                    "cell_type": None,
                    "edit_mode": None,
                },
            }
        )
        assert payload.tool_input.new_source is None


class TestAskUserQuestionPayload:
    @staticmethod
    def test_parses_questions_and_options() -> None:
        payload = AskUserQuestionPayload.model_validate(
            ASK_USER_QUESTION_PAYLOAD
        )
        question = payload.tool_input.questions[0]
        assert question.question == "Which library?"
        assert not question.multi_select
        assert question.options[0].label == "pydantic"
        assert question.options[0].description == "Validation"
        assert question.options[1].description is None

    @staticmethod
    def test_rejects_undeclared_option_field() -> None:
        bad_option = {"label": "x", "description": None, "extra": True}
        bad_question = {
            "question": "Q?",
            "header": "H",
            "multiSelect": None,
            "options": [bad_option],
        }
        with pytest.raises(ValidationError):
            AskUserQuestionPayload.model_validate(
                {
                    **ASK_USER_QUESTION_PAYLOAD,
                    "tool_input": {"questions": [bad_question]},
                }
            )

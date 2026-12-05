from typing import Literal

from claude_code_payloads._pre_tool_use_payload import (
    PreToolUsePayload,
)
from claude_code_payloads._tool_name import ToolName
from claude_code_payloads.ask_user_question._ask_user_question_input import (
    AskUserQuestionInput,
)


class AskUserQuestionPayload(PreToolUsePayload):
    tool_name: Literal[ToolName.ASK_USER_QUESTION]
    tool_input: AskUserQuestionInput

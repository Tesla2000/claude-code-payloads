from typing import Literal

from claude_code_payloads._pre_tool_use_payload import (
    PreToolUsePayload,
)
from claude_code_payloads._tool_name import ToolName
from claude_code_payloads.edit._edit_input import EditInput


class EditPayload(PreToolUsePayload):
    tool_name: Literal[ToolName.EDIT]
    tool_input: EditInput

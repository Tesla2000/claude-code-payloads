from typing import Literal

from claude_code_payloads._pre_tool_use_payload import (
    PreToolUsePayload,
)
from claude_code_payloads._tool_name import ToolName
from claude_code_payloads.multi_edit._multi_edit_input import (
    MultiEditInput,
)


class MultiEditPayload(PreToolUsePayload):
    tool_name: Literal[ToolName.MULTI_EDIT]
    tool_input: MultiEditInput

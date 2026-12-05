from typing import Literal

from claude_code_payloads._pre_tool_use_payload import (
    PreToolUsePayload,
)
from claude_code_payloads._tool_name import ToolName
from claude_code_payloads.write._write_input import (
    WriteInput,
)


class WritePayload(PreToolUsePayload):
    tool_name: Literal[ToolName.WRITE]
    tool_input: WriteInput

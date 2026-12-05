from typing import Literal

from claude_code_payloads._pre_tool_use_payload import (
    PreToolUsePayload,
)
from claude_code_payloads._tool_name import ToolName
from claude_code_payloads.notebook_edit._notebook_edit_input import (
    NotebookEditInput,
)


class NotebookEditPayload(PreToolUsePayload):
    tool_name: Literal[ToolName.NOTEBOOK_EDIT]
    tool_input: NotebookEditInput

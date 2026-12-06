from typing import Literal, Optional

from claude_code_payloads._effort import Effort
from claude_code_payloads._hook_event_name import HookEventName
from claude_code_payloads._hook_payload import HookPayload


class PreToolUsePayload(HookPayload):
    hook_event_name: Literal[HookEventName.PRE_TOOL_USE]
    permission_mode: str
    tool_use_id: str
    effort: Optional[Effort] = None

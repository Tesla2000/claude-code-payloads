from typing import Literal, Optional

from claude_code_payloads._hook_event_name import HookEventName
from claude_code_payloads._hook_payload import HookPayload


class PromptPayload(HookPayload):
    """UserPromptSubmit."""

    hook_event_name: Literal[HookEventName.USER_PROMPT_SUBMIT]
    permission_mode: str
    prompt: str
    session_title: Optional[str] = None

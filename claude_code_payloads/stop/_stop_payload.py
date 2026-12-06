from typing import Literal, Optional

from claude_code_payloads._effort import Effort
from claude_code_payloads._hook_event_name import HookEventName
from claude_code_payloads._hook_payload import HookPayload
from claude_code_payloads.stop.task._background_task import BackgroundTask


class StopPayload(HookPayload):
    """Stop. Non-empty background_tasks means work is still running."""

    hook_event_name: Literal[HookEventName.STOP]
    permission_mode: str
    stop_hook_active: bool
    last_assistant_message: Optional[str]
    background_tasks: tuple[BackgroundTask, ...]
    # Only ever [] in captures so far; its item shape is unknown.
    session_crons: tuple[object, ...]
    effort: Optional[Effort] = None

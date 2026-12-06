from typing import Literal, Optional

from claude_code_payloads._hook_event_name import HookEventName
from claude_code_payloads._hook_payload import HookPayload


class NotificationPayload(HookPayload):
    hook_event_name: Literal[HookEventName.NOTIFICATION]
    message: str
    notification_type: str
    title: Optional[str] = None

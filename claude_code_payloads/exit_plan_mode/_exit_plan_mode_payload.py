from typing import Literal, Optional

from claude_code_payloads._effort import Effort
from claude_code_payloads._hook_event_name import HookEventName
from claude_code_payloads._hook_payload import HookPayload
from claude_code_payloads._tool_name import ToolName
from claude_code_payloads.exit_plan_mode._exit_plan_mode_result import (
    ExitPlanModeResult,
)
from claude_code_payloads.exit_plan_mode._no_tool_input import (
    NoToolInput,
)


class ExitPlanModePayload(HookPayload):
    hook_event_name: Literal[HookEventName.POST_TOOL_USE]
    permission_mode: str
    tool_name: Literal[ToolName.EXIT_PLAN_MODE]
    tool_use_id: str
    effort: Optional[Effort] = None
    tool_response: ExitPlanModeResult
    duration_ms: int
    tool_input: NoToolInput

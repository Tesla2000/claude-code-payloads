from claude_code_payloads._strict_model import StrictModel


class NoToolInput(StrictModel):
    """tool_input with no fields: Claude sends {} for ExitPlanMode on PostToolUse."""

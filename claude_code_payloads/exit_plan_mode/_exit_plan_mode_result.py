from pydantic import Field

from claude_code_payloads._strict_model import StrictModel


class ExitPlanModeResult(StrictModel):
    """tool_response of ExitPlanMode on PostToolUse."""

    plan: str
    is_agent: bool = Field(validation_alias="isAgent")
    file_path: str = Field(validation_alias="filePath")

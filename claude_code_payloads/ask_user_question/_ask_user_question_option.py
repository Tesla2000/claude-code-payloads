from typing import Optional

from claude_code_payloads._strict_model import StrictModel


class AskUserQuestionOption(StrictModel):
    label: str
    description: Optional[str]

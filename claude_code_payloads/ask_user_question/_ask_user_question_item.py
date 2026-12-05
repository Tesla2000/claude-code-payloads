from typing import Optional

from pydantic import Field

from claude_code_payloads._strict_model import StrictModel
from claude_code_payloads.ask_user_question._ask_user_question_option import (
    AskUserQuestionOption,
)


class AskUserQuestionItem(StrictModel):
    question: str
    header: str
    options: tuple[AskUserQuestionOption, ...]
    multi_select: Optional[bool] = Field(validation_alias="multiSelect")

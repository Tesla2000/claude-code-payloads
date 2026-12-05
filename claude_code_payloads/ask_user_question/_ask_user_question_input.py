from claude_code_payloads._strict_model import StrictModel
from claude_code_payloads.ask_user_question._ask_user_question_item import (
    AskUserQuestionItem,
)


class AskUserQuestionInput(StrictModel):
    questions: tuple[AskUserQuestionItem, ...]

from typing import Union

from claude_code_payloads.ask_user_question._ask_user_question_payload import (
    AskUserQuestionPayload,
)
from claude_code_payloads.edit._edit_payload import EditPayload
from claude_code_payloads.exit_plan_mode._exit_plan_mode_payload import (
    ExitPlanModePayload,
)
from claude_code_payloads.multi_edit._multi_edit_payload import (
    MultiEditPayload,
)
from claude_code_payloads.notebook_edit._notebook_edit_payload import (
    NotebookEditPayload,
)
from claude_code_payloads.notification._notification_payload import (
    NotificationPayload,
)
from claude_code_payloads.prompt._prompt_payload import PromptPayload
from claude_code_payloads.stop._stop_payload import StopPayload
from claude_code_payloads.write._write_payload import WritePayload

Payload = Union[
    AskUserQuestionPayload,
    EditPayload,
    ExitPlanModePayload,
    MultiEditPayload,
    NotebookEditPayload,
    NotificationPayload,
    PromptPayload,
    StopPayload,
    WritePayload,
]

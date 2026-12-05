from typing import Optional

from claude_code_payloads._strict_model import StrictModel


class Task(StrictModel):
    id: str
    status: str
    description: Optional[str]

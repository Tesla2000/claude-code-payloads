from typing import Optional

from claude_code_payloads._strict_model import StrictModel


class HookPayload(StrictModel):
    """Fields shared by hook events.

    Claude Code omits the Optional ones when they do not apply.
    """

    session_id: str
    transcript_path: str
    cwd: str
    prompt_id: Optional[str] = None
    scratchpad_dir: Optional[str] = None
    agent_id: Optional[str] = None
    agent_type: Optional[str] = None

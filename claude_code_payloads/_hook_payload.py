from claude_code_payloads._strict_model import StrictModel


class HookPayload(StrictModel):
    """Fields every captured hook event carries."""

    session_id: str
    transcript_path: str
    cwd: str
    prompt_id: str
    scratchpad_dir: str

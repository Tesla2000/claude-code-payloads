from claude_code_payloads._strict_model import StrictModel
from claude_code_payloads.multi_edit._replacement import (
    Replacement,
)


class MultiEditInput(StrictModel):
    # Not in the published docs; shape taken from observed MultiEdit calls.
    file_path: str
    edits: tuple[Replacement, ...]

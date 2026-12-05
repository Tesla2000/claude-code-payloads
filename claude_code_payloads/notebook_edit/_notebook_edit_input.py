from typing import Optional

from claude_code_payloads._strict_model import StrictModel


class NotebookEditInput(StrictModel):
    # Not in the published docs; the optional fields are unverified.
    notebook_path: str
    new_source: Optional[str]
    cell_id: Optional[str]
    cell_type: Optional[str]
    edit_mode: Optional[str]

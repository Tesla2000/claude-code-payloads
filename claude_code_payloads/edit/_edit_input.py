from claude_code_payloads._strict_model import StrictModel


class EditInput(StrictModel):
    file_path: str
    old_string: str
    new_string: str
    replace_all: bool

from claude_code_payloads._strict_model import StrictModel


class Replacement(StrictModel):
    old_string: str
    new_string: str
    replace_all: bool

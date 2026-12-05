from claude_code_payloads._strict_model import StrictModel


class WriteInput(StrictModel):
    file_path: str
    content: str

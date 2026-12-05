import pytest
from pydantic import ValidationError

from claude_code_payloads import Effort


class TestStrictModel:
    @staticmethod
    def test_rejects_undeclared_fields() -> None:
        with pytest.raises(ValidationError):
            Effort.model_validate({"level": "high", "extra": 1})

    @staticmethod
    def test_is_frozen() -> None:
        effort = Effort(level="high")
        with pytest.raises(ValidationError):
            effort.level = "low"

    @staticmethod
    def test_forbids_extra_and_freezes_config() -> None:
        assert Effort.model_config["extra"] == "forbid"
        assert Effort.model_config["frozen"] is True

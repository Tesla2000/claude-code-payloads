from pydantic import BaseModel, ConfigDict


class StrictModel(BaseModel):
    """Frozen model that rejects any field its schema does not declare."""

    model_config = ConfigDict(frozen=True, extra="forbid")

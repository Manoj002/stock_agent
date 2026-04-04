# move TradeInput and HumanDecisionInput here
from pydantic import BaseModel, validator
from typing import Literal

class TradeInput(BaseModel):
    budget: float

    @validator("budget")
    def budget_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Budget must be positive")
        if v > 1_000_000:
            raise ValueError("Budget exceeds maximum allowed")
        return v

class HumanDecisionInput(BaseModel):
    human_decision: Literal["APPROVED", "REJECTED"]
from typing import TypedDict, Optional, Literal

class StockState(TypedDict):
    budget: float
    stock_name: Optional[str]
    stock_price: Optional[float]
    recommendation: Optional[dict]
    fundamental_analysis: Optional[str]
    sentimental_analysis: Optional[str]
    human_decision: Literal["APPROVED", "REJECTED"]
    trade_status: Literal["EXECUTED", "REJECTED", "PENDING"]
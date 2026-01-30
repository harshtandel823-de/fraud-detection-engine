from pydantic import BaseModel
from datetime import datetime

class TransactionRequest(BaseModel):
    user_id: str
    amount: float
    merchant: str
    location: str
    timestamp: datetime


class FraudResponse(BaseModel):
    decision: str
    risk_score: float
    reasons: list[str]

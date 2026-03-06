"""Transaction models for ingestion and display."""
from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel


class TransactionCreate(BaseModel):
    from_account_id: str
    to_account_id: str
    amount: Decimal
    currency: str = "INR"
    timestamp: Optional[datetime] = None
    device_id: Optional[str] = None
    location_id: Optional[str] = None
    metadata: Optional[dict] = None


class TransactionRead(BaseModel):
    id: str
    from_account_id: str
    to_account_id: str
    amount: Decimal
    currency: str
    timestamp: datetime
    risk_score: Optional[float] = None
    status: str = "processed"

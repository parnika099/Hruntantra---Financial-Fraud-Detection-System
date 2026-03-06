"""Alert models for fraud detection."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class AlertRead(BaseModel):
    id: str
    entity_type: str
    entity_id: str
    risk_score: float
    severity: str  # low, medium, high, critical
    summary: str
    explanation: Optional[str] = None
    status: str  # open, investigating, resolved
    created_at: datetime
    updated_at: Optional[datetime] = None

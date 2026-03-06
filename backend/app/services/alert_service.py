"""Fraud alert service."""
from datetime import datetime
from typing import List, Optional
import uuid

from ..models.alerts import AlertRead


# Demo alerts (replace with DB in production)
_demo_alerts = [
    {
        "id": "alt-001",
        "entity_type": "Account",
        "entity_id": "acc-001",
        "risk_score": 82.0,
        "severity": "high",
        "summary": "Connected to 4 suspicious accounts; transaction volume spike",
        "explanation": "Account linked to known fraud network. Sudden 3x volume increase in 24h.",
        "status": "open",
        "created_at": datetime.utcnow(),
        "updated_at": None,
    },
    {
        "id": "alt-002",
        "entity_type": "Transaction",
        "entity_id": "tx-001",
        "risk_score": 65.0,
        "severity": "medium",
        "summary": "Device linked to previous fraud case",
        "explanation": "Same device used in resolved fraud case #F-2024-012.",
        "status": "investigating",
        "created_at": datetime.utcnow(),
        "updated_at": None,
    },
]


async def list_alerts(
    status: Optional[str] = None,
    severity: Optional[str] = None,
    limit: int = 50,
    offset: int = 0,
) -> List[AlertRead]:
    filtered = _demo_alerts
    if status:
        filtered = [a for a in filtered if a["status"] == status]
    if severity:
        filtered = [a for a in filtered if a["severity"] == severity]
    slice_ = filtered[offset : offset + limit]
    return [AlertRead(**a) for a in slice_]


async def get_alert(alert_id: str) -> AlertRead:
    for a in _demo_alerts:
        if a["id"] == alert_id:
            return AlertRead(**a)
    raise ValueError(f"Alert {alert_id} not found")

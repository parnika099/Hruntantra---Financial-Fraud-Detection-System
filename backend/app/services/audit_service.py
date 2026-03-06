"""Audit logging service (SIEM-style)."""
from datetime import datetime
from typing import List, Optional
import uuid

from ..models.audit import AuditLogRead


_demo_logs = [
    {
        "id": "log-001",
        "event_type": "login",
        "actor_id": "usr-001",
        "resource_type": None,
        "resource_id": None,
        "details": {"success": True},
        "timestamp": datetime.utcnow(),
    },
    {
        "id": "log-002",
        "event_type": "alert_triggered",
        "actor_id": None,
        "resource_type": "Alert",
        "resource_id": "alt-001",
        "details": {"risk_score": 82},
        "timestamp": datetime.utcnow(),
    },
]


async def list_logs(
    event_type: Optional[str] = None,
    actor_id: Optional[str] = None,
    limit: int = 100,
    offset: int = 0,
) -> List[AuditLogRead]:
    filtered = _demo_logs
    if event_type:
        filtered = [l for l in filtered if l["event_type"] == event_type]
    if actor_id:
        filtered = [l for l in filtered if l.get("actor_id") == actor_id]
    slice_ = filtered[offset : offset + limit]
    return [AuditLogRead(**l) for l in slice_]

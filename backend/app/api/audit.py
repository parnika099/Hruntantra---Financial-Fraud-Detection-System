"""Audit logs API (SIEM-style)."""
from typing import List

from fastapi import APIRouter, Depends, Query

from ..models.audit import AuditLogRead
from ..services import audit_service
from ..services.auth_service import get_current_user_with_rbac


router = APIRouter()


@router.get("/", response_model=List[AuditLogRead])
async def list_audit_logs(
    event_type: str | None = Query(None, description="Filter by event type"),
    actor_id: str | None = Query(None, description="Filter by actor"),
    limit: int = 100,
    offset: int = 0,
    _: dict = Depends(get_current_user_with_rbac(["Admin", "Auditor"])),
):
    return await audit_service.list_logs(
        event_type=event_type,
        actor_id=actor_id,
        limit=limit,
        offset=offset,
    )

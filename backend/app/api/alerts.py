"""Fraud alerts API."""
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query

from ..models.alerts import AlertRead
from ..services import alert_service
from ..services.auth_service import get_current_user_with_rbac


router = APIRouter()


@router.get("/", response_model=List[AlertRead])
async def list_alerts(
    status: str | None = Query(None, description="Filter by status"),
    severity: str | None = Query(None, description="Filter by severity"),
    limit: int = 50,
    offset: int = 0,
    _: dict = Depends(get_current_user_with_rbac(["Admin", "Fraud Analyst", "Auditor", "Investigator"])),
):
    return await alert_service.list_alerts(status=status, severity=severity, limit=limit, offset=offset)


@router.get("/{alert_id}", response_model=AlertRead)
async def get_alert(
    alert_id: str,
    _: dict = Depends(get_current_user_with_rbac(["Admin", "Fraud Analyst", "Auditor", "Investigator"])),
):
    try:
        return await alert_service.get_alert(alert_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Alert not found")

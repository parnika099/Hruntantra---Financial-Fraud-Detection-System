"""Admin panel API."""
from typing import List

from fastapi import APIRouter, Depends

from ..models.admin import UserAdminRead, RoleUpdate
from ..services import admin_service
from ..services.auth_service import get_current_user_with_rbac


router = APIRouter()


@router.get("/users", response_model=List[UserAdminRead])
async def list_users(
    _: dict = Depends(get_current_user_with_rbac(["Admin"])),
):
    return await admin_service.list_users()


@router.patch("/users/{user_id}/role")
async def update_user_role(
    user_id: str,
    payload: RoleUpdate,
    _: dict = Depends(get_current_user_with_rbac(["Admin"])),
):
    return await admin_service.update_user_role(user_id, payload.role)

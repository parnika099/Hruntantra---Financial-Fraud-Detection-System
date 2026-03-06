"""Admin user management service."""
from typing import List

from ..models.admin import UserAdminRead
from ..services.auth_service import DEMO_USERS


async def list_users() -> List[UserAdminRead]:
    return [
        UserAdminRead(
            id=u["id"],
            email=u["email"],
            role=u["role"],
            full_name=u.get("full_name"),
            is_active=True,
        )
        for u in DEMO_USERS.values()
    ]


async def update_user_role(user_id: str, role: str) -> dict:
    # In production, persist to DB
    return {"user_id": user_id, "role": role, "updated": True}

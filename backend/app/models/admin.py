"""Admin models."""
from typing import Optional
from pydantic import BaseModel


class UserAdminRead(BaseModel):
    id: str
    email: str
    role: str
    full_name: Optional[str] = None
    is_active: bool = True


class RoleUpdate(BaseModel):
    role: str  # Admin, Fraud Analyst, Auditor, Investigator

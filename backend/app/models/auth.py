"""Auth-related Pydantic models."""
from pydantic import BaseModel, EmailStr
from typing import Optional


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    expires_in: int = 3600


class UserRead(BaseModel):
    id: str
    email: str
    role: str
    full_name: Optional[str] = None

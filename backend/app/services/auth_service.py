"""Authentication and RBAC service."""
from typing import List

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import bcrypt
from jose import JWTError, jwt
from datetime import datetime, timedelta
import os

from ..models.auth import Token, UserLogin, UserRead

security = HTTPBearer()
SECRET_KEY = os.getenv("JWT_SECRET", "runa-tantra-dev-secret-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def _hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def _verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())


# In-memory demo users (replace with DB lookup in production)
DEMO_USERS = {
    "admin@runa-tantra.dev": {
        "id": "usr-001",
        "email": "admin@runa-tantra.dev",
        "password_hash": _hash_password("admin123"),
        "role": "Admin",
        "full_name": "Admin User",
    },
    "analyst@runa-tantra.dev": {
        "id": "usr-002",
        "email": "analyst@runa-tantra.dev",
        "password_hash": _hash_password("analyst123"),
        "role": "Fraud Analyst",
        "full_name": "Fraud Analyst",
    },
}


def _create_access_token(subject: str, role: str) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": subject, "role": role, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


async def authenticate_user(payload: UserLogin) -> Token | None:
    user = DEMO_USERS.get(payload.email)
    if not user or not _verify_password(payload.password, user["password_hash"]):
        return None
    access_token = _create_access_token(user["id"], user["role"])
    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> UserRead:
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        role = payload.get("role", "")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")
        # Look up user (simplified)
        for u in DEMO_USERS.values():
            if u["id"] == user_id:
                return UserRead(id=u["id"], email=u["email"], role=u["role"], full_name=u.get("full_name"))
        return UserRead(id=user_id, email="", role=role, full_name=None)
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")


def get_current_user_with_rbac(allowed_roles: List[str]):
    """Returns a FastAPI dependency that enforces role-based access."""

    async def _check(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
        user = await get_current_user(credentials)
        if user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Role '{user.role}' not allowed for this operation",
            )
        return {"user": user}

    return _check

from fastapi import APIRouter, Depends, HTTPException, status

from ..models.auth import Token, UserLogin, UserRead
from ..services import auth_service


router = APIRouter()


@router.post("/login", response_model=Token)
async def login(payload: UserLogin):
    token = await auth_service.authenticate_user(payload)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return token


@router.get("/me", response_model=UserRead)
async def get_me(current_user: UserRead = Depends(auth_service.get_current_user)):
    return current_user


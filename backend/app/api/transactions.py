from typing import List

from fastapi import APIRouter, Depends

from ..models.transactions import TransactionCreate, TransactionRead
from ..services import transaction_service
from ..services.auth_service import get_current_user_with_rbac


router = APIRouter()


@router.post("/", response_model=TransactionRead)
async def ingest_transaction(
    tx: TransactionCreate,
    _: dict = Depends(get_current_user_with_rbac(["Admin", "Fraud Analyst"])),
):
    return await transaction_service.ingest_transaction(tx)


@router.get("/", response_model=List[TransactionRead])
async def list_transactions(
    limit: int = 100,
    offset: int = 0,
    _: dict = Depends(get_current_user_with_rbac(["Admin", "Fraud Analyst", "Auditor", "Investigator"])),
):
    return await transaction_service.list_transactions(limit=limit, offset=offset)


"""Transaction ingestion and listing service."""
from datetime import datetime
from decimal import Decimal
from typing import List
import uuid

from ..models.transactions import TransactionCreate, TransactionRead


# In-memory store for demo (replace with Postgres + Neo4j in production)
_transactions: List[dict] = []


async def ingest_transaction(tx: TransactionCreate) -> TransactionRead:
    tx_id = f"tx-{uuid.uuid4().hex[:12]}"
    record = {
        "id": tx_id,
        "from_account_id": tx.from_account_id,
        "to_account_id": tx.to_account_id,
        "amount": tx.amount,
        "currency": tx.currency,
        "timestamp": tx.timestamp or datetime.utcnow(),
        "risk_score": None,
        "status": "processed",
    }
    _transactions.append(record)
    return TransactionRead(**record)


async def list_transactions(limit: int = 100, offset: int = 0) -> List[TransactionRead]:
    slice_ = _transactions[offset : offset + limit]
    return [TransactionRead(**r) for r in slice_]

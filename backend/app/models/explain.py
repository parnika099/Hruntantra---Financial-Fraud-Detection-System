"""Explainability models for Graph RAG."""
from typing import List
from pydantic import BaseModel


class RiskExplanationRequest(BaseModel):
    entity_type: str
    entity_id: str
    risk_score: float


class RiskExplanationResponse(BaseModel):
    entity_id: str
    risk_score: float
    summary: str
    reasons: List[str]
    graph_context: str | None = None

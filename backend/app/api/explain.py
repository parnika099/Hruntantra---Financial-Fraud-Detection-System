"""Explainable AI / Graph RAG API."""
from fastapi import APIRouter, Depends

from ..models.explain import RiskExplanationRequest, RiskExplanationResponse
from ..services.auth_service import get_current_user_with_rbac
from ..rag_engine import explainability_service


router = APIRouter()


@router.post("/risk", response_model=RiskExplanationResponse)
async def explain_risk(
    request: RiskExplanationRequest,
    _: dict = Depends(get_current_user_with_rbac(["Admin", "Fraud Analyst", "Auditor", "Investigator"])),
):
    return await explainability_service.generate_explanation(request)

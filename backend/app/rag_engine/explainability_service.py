"""Graph RAG explainability service for risk decisions."""
from ..models.explain import RiskExplanationRequest, RiskExplanationResponse


async def generate_explanation(request: RiskExplanationRequest) -> RiskExplanationResponse:
    """Generate human-readable explanation using Graph RAG pipeline.
    
    Pipeline: retrieve graph substructure -> convert to text -> LLM -> explanation
    """
    # Demo response; in production: LangChain/LlamaIndex + graph context
    reasons = []
    if request.risk_score >= 70:
        reasons.append("Connected to multiple suspicious accounts")
    if request.risk_score >= 50:
        reasons.append("Transaction volume increased suddenly")
    reasons.append("Device linked to previous fraud case")
    
    return RiskExplanationResponse(
        entity_id=request.entity_id,
        risk_score=request.risk_score,
        summary=f"Risk score {request.risk_score:.0f} for {request.entity_type} {request.entity_id}",
        reasons=reasons,
        graph_context="User -> Account -> 4 suspicious accounts; Device shared with fraud case.",
    )

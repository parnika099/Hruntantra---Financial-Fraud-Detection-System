from fastapi import APIRouter, Depends

from ..models.graph import EntityNeighborhoodQuery, EntityNeighborhoodResponse
from ..services.auth_service import get_current_user_with_rbac
from ..graph_engine import graph_queries


router = APIRouter()


@router.post("/neighborhood", response_model=EntityNeighborhoodResponse)
async def get_entity_neighborhood(
    query: EntityNeighborhoodQuery,
    _: dict = Depends(get_current_user_with_rbac(["Admin", "Fraud Analyst", "Investigator"])),
):
    return await graph_queries.get_entity_neighborhood(query)


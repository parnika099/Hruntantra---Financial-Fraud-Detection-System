"""Neo4j graph queries for entity neighborhoods."""
from ..models.graph import (
    EntityNeighborhoodQuery,
    EntityNeighborhoodResponse,
    GraphNode,
    GraphEdge,
)

# Demo data when Neo4j is not connected
_DEMO_NODES = [
    GraphNode(id="usr-001", label="User 1", type="User", properties={"email": "user1@example.com"}),
    GraphNode(id="acc-001", label="Account A", type="Account", properties={"balance": 10000}),
    GraphNode(id="acc-002", label="Account B", type="Account", properties={"balance": 5000}),
    GraphNode(id="tx-001", label="Transaction 1", type="Transaction", properties={"amount": 500}),
    GraphNode(id="dev-001", label="Device X", type="Device", properties={"fingerprint": "fp-xyz"}),
]
_DEMO_EDGES = [
    GraphEdge(source="usr-001", target="acc-001", type="OWNS", properties={}),
    GraphEdge(source="acc-001", target="tx-001", type="SENDS", properties={}),
    GraphEdge(source="tx-001", target="acc-002", type="TO", properties={}),
    GraphEdge(source="usr-001", target="dev-001", type="USES", properties={}),
]


async def get_entity_neighborhood(query: EntityNeighborhoodQuery) -> EntityNeighborhoodResponse:
    """Fetch graph neighborhood around an entity (Neo4j or demo fallback)."""
    # In production: run Cypher query like:
    # MATCH (n {id: $entity_id})-[r*1..depth]-(m) RETURN n, r, m
    return EntityNeighborhoodResponse(nodes=_DEMO_NODES, edges=_DEMO_EDGES)

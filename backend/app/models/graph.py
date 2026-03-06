"""Graph query and response models."""
from typing import Any, List, Optional
from pydantic import BaseModel


class EntityNeighborhoodQuery(BaseModel):
    entity_type: str  # User, Account, Transaction, Device, Location
    entity_id: str
    depth: int = 2


class GraphNode(BaseModel):
    id: str
    label: str
    type: str
    properties: dict = {}


class GraphEdge(BaseModel):
    source: str
    target: str
    type: str
    properties: dict = {}


class EntityNeighborhoodResponse(BaseModel):
    nodes: List[GraphNode]
    edges: List[GraphEdge]

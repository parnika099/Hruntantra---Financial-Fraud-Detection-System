"""Graph algorithms for financial intelligence."""
from typing import List, Optional
import networkx as nx


def find_paths_between(
    graph: nx.Graph,
    source: str,
    target: str,
    max_depth: int = 5,
) -> List[List[str]]:
    """Find all simple paths between two nodes up to max_depth."""
    try:
        paths = nx.all_simple_paths(graph, source, target, cutoff=max_depth)
        return [list(p) for p in paths]
    except (nx.NodeNotFound, nx.NetworkXNoPath):
        return []


def get_neighborhood(graph: nx.Graph, node: str, depth: int = 2) -> nx.Graph:
    """Extract subgraph around a node up to given depth."""
    if node not in graph:
        return nx.Graph()
    nodes = {node}
    current = {node}
    for _ in range(depth):
        next_layer = set()
        for n in current:
            next_layer.update(graph.neighbors(n))
        nodes.update(next_layer)
        current = next_layer
    return graph.subgraph(nodes).copy()

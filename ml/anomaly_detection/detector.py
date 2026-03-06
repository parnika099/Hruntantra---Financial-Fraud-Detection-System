"""Graph anomaly detection for fraud rings, circular flows, and unusual clusters."""
from typing import List, Tuple
import networkx as nx


def detect_fraud_rings(graph: nx.DiGraph, min_cycle_length: int = 3) -> List[List[str]]:
    """Detect circular transaction flows (potential fraud rings)."""
    cycles = []
    try:
        for cycle in nx.simple_cycles(graph):
            if len(cycle) >= min_cycle_length:
                cycles.append(list(cycle))
    except nx.NetworkXNoCycle:
        pass
    return cycles


def detect_unusual_clusters(graph: nx.Graph, threshold: float = 2.0) -> List[List[str]]:
    """Detect account clusters with unusually high connectivity."""
    clusters = list(nx.connected_components(graph))
    mean_size = sum(len(c) for c in clusters) / max(len(clusters), 1)
    return [list(c) for c in clusters if len(c) >= mean_size * threshold]


def compute_anomaly_score(graph: nx.Graph, node: str) -> float:
    """Compute anomaly score for a node based on graph structure."""
    if node not in graph:
        return 0.0
    degree = graph.degree(node)
    # Simple heuristic: high degree + clustering coefficient
    try:
        clustering = nx.clustering(graph, node)
    except Exception:
        clustering = 0.0
    return min(100.0, (degree * 10) + (clustering * 50))

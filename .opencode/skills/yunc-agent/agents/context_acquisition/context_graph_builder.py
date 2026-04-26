"""Context graph builder: constructs a structured graph from scored signals."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .signal_extractor import Signal


@dataclass
class ContextNode:
    id: str
    label: str
    node_type: str
    signals: list[Signal] = field(default_factory=list)
    confidence: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "label": self.label,
            "node_type": self.node_type,
            "signals": [s.to_dict() for s in self.signals],
            "confidence": self.confidence,
            "metadata": self.metadata,
        }


@dataclass
class ContextEdge:
    source: str
    target: str
    relation: str
    weight: float = 1.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "source": self.source,
            "target": self.target,
            "relation": self.relation,
            "weight": self.weight,
        }


@dataclass
class ContextGraph:
    nodes: list[ContextNode] = field(default_factory=list)
    edges: list[ContextEdge] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "nodes": [n.to_dict() for n in self.nodes],
            "edges": [e.to_dict() for e in self.edges],
        }


class ContextGraphBuilder:
    def build(self, signals: list[Signal]) -> ContextGraph:
        graph = ContextGraph()
        nodes_by_id: dict[str, ContextNode] = {}
        for sig in signals:
            node_id = f"{sig.category}_{hash(sig.text) % 100000:05d}"
            if node_id not in nodes_by_id:
                nodes_by_id[node_id] = ContextNode(
                    id=node_id,
                    label=sig.text[:80],
                    node_type=sig.category,
                    signals=[],
                    confidence=0.0,
                )
            nodes_by_id[node_id].signals.append(sig)
            nodes_by_id[node_id].confidence = max(
                nodes_by_id[node_id].confidence, sig.confidence
            )

        graph.nodes = list(nodes_by_id.values())
        graph.edges = self._infer_edges(graph.nodes)
        return graph

    def _infer_edges(self, nodes: list[ContextNode]) -> list[ContextEdge]:
        edges: list[ContextEdge] = []
        for i, n1 in enumerate(nodes):
            for n2 in nodes[i + 1 :]:
                relation = self._relation_between(n1, n2)
                if relation:
                    edges.append(
                        ContextEdge(
                            source=n1.id,
                            target=n2.id,
                            relation=relation,
                            weight=(n1.confidence + n2.confidence) / 2,
                        )
                    )
        return edges

    def _relation_between(self, n1: ContextNode, n2: ContextNode) -> str | None:
        if n1.node_type == "constraint" and n2.node_type == "failure_mode":
            return "mitigates"
        if n1.node_type == "pattern" and n2.node_type == "constraint":
            return "supports"
        if n1.node_type == "failure_mode" and n2.node_type == "failure_mode":
            return "correlates_with"
        if n1.node_type == "heuristic" and n2.node_type == "pattern":
            return "refines"
        if n1.node_type == n2.node_type:
            return "related_to"
        return None

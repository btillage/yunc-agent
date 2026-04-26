"""Query planner for multi-axis research generation."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class QueryAxis(str, Enum):
    TECHNICAL = "technical"
    BEHAVIORAL = "behavioral"
    OPERATIONAL = "operational"
    FAILURE_BASED = "failure-based"


@dataclass
class ResearchQuery:
    axis: QueryAxis
    query: str
    rationale: str
    priority: int = 0
    tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "axis": self.axis.value,
            "query": self.query,
            "rationale": self.rationale,
            "priority": self.priority,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ResearchQuery:
        return cls(
            axis=QueryAxis(data["axis"]),
            query=data["query"],
            rationale=data["rationale"],
            priority=data.get("priority", 0),
            tags=data.get("tags", []),
        )


class QueryPlanner:
    """Generates multi-axis research queries from an input idea or codebase summary."""

    def __init__(self, min_queries_per_axis: int = 2, max_queries_total: int = 20):
        self.min_queries_per_axis = min_queries_per_axis
        self.max_queries_total = max_queries_total

    def plan(self, input_text: str, codebase_summary: dict[str, Any] | None = None) -> list[ResearchQuery]:
        queries: list[ResearchQuery] = []
        context = input_text.strip()
        if codebase_summary:
            context += f" | codebase: {json.dumps(codebase_summary, default=str)}"

        queries.extend(self._technical_queries(context))
        queries.extend(self._behavioral_queries(context))
        queries.extend(self._operational_queries(context))
        queries.extend(self._failure_queries(context))

        queries.sort(key=lambda q: q.priority, reverse=True)
        return queries[: self.max_queries_total]

    def _technical_queries(self, context: str) -> list[ResearchQuery]:
        return [
            ResearchQuery(
                axis=QueryAxis.TECHNICAL,
                query=f"best practices and design patterns for {context}",
                rationale="Establish baseline technical constraints and patterns.",
                priority=10,
                tags=["patterns", "architecture"],
            ),
            ResearchQuery(
                axis=QueryAxis.TECHNICAL,
                query=f"common implementation pitfalls and anti-patterns in {context}",
                rationale="Identify known failure patterns before implementation.",
                priority=9,
                tags=["pitfalls", "anti-patterns"],
            ),
            ResearchQuery(
                axis=QueryAxis.TECHNICAL,
                query=f"latest standards and RFCs related to {context}",
                rationale="Ensure compliance with current standards.",
                priority=7,
                tags=["standards", "compliance"],
            ),
        ]

    def _behavioral_queries(self, context: str) -> list[ResearchQuery]:
        return [
            ResearchQuery(
                axis=QueryAxis.BEHAVIORAL,
                query=f"user expectations and UX patterns for {context}",
                rationale="Align implementation with user mental models.",
                priority=8,
                tags=["ux", "user-behavior"],
            ),
            ResearchQuery(
                axis=QueryAxis.BEHAVIORAL,
                query=f"accessibility and inclusivity requirements for {context}",
                rationale="Capture non-functional behavioral constraints.",
                priority=6,
                tags=["a11y", "inclusivity"],
            ),
        ]

    def _operational_queries(self, context: str) -> list[ResearchQuery]:
        return [
            ResearchQuery(
                axis=QueryAxis.OPERATIONAL,
                query=f"deployment and scaling considerations for {context}",
                rationale="Understand runtime and infrastructure constraints.",
                priority=8,
                tags=["deployment", "scaling"],
            ),
            ResearchQuery(
                axis=QueryAxis.OPERATIONAL,
                query=f"security hardening and monitoring for {context}",
                rationale="Operational security must be designed in.",
                priority=9,
                tags=["security", "monitoring"],
            ),
        ]

    def _failure_queries(self, context: str) -> list[ResearchQuery]:
        return [
            ResearchQuery(
                axis=QueryAxis.FAILURE_BASED,
                query=f"known CVEs and security incidents related to {context}",
                rationale="Historical failures predict future failure modes.",
                priority=10,
                tags=["cve", "incidents"],
            ),
            ResearchQuery(
                axis=QueryAxis.FAILURE_BASED,
                query=f"post-mortems and outage reports for systems like {context}",
                rationale="Learn from real-world operational failures.",
                priority=9,
                tags=["post-mortem", "outage"],
            ),
            ResearchQuery(
                axis=QueryAxis.FAILURE_BASED,
                query=f"edge cases and stress test results for {context}",
                rationale="Identify boundary conditions.",
                priority=7,
                tags=["edge-cases", "stress-tests"],
            ),
        ]

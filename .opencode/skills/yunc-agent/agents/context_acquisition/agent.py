"""CAA orchestrator: composes all CAA submodules into a callable pipeline."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from .query_planner import QueryPlanner, ResearchQuery
from .research_loop import ResearchLoop, ResearchArtifact
from .signal_extractor import Signal, SignalExtractor
from .credibility_engine import CredibilityEngine
from .context_graph_builder import ContextGraph, ContextGraphBuilder


@dataclass
class ContextAcquisitionResult:
    input_text: str
    queries: list[ResearchQuery] = field(default_factory=list)
    artifacts: list[ResearchArtifact] = field(default_factory=list)
    signals: list[Signal] = field(default_factory=list)
    graph: ContextGraph | None = None
    convergence_reached: bool = False
    iterations_run: int = 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "input_text": self.input_text,
            "queries": [q.to_dict() for q in self.queries],
            "artifacts": [a.to_dict() for a in self.artifacts],
            "signals": [s.to_dict() for s in self.signals],
            "graph": self.graph.to_dict() if self.graph else None,
            "convergence_reached": self.convergence_reached,
            "iterations_run": self.iterations_run,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, default=str)


class ContextAcquisitionAgent:
    def __init__(
        self,
        query_planner: QueryPlanner | None = None,
        research_loop: ResearchLoop | None = None,
        signal_extractor: SignalExtractor | None = None,
        credibility_engine: CredibilityEngine | None = None,
        graph_builder: ContextGraphBuilder | None = None,
    ):
        self.query_planner = query_planner or QueryPlanner()
        self.research_loop = research_loop or ResearchLoop()
        self.signal_extractor = signal_extractor or SignalExtractor()
        self.credibility_engine = credibility_engine or CredibilityEngine()
        self.graph_builder = graph_builder or ContextGraphBuilder()

    async def run(self, input_text: str, codebase_summary: dict[str, Any] | None = None) -> ContextAcquisitionResult:
        result = ContextAcquisitionResult(input_text=input_text)
        result.queries = self.query_planner.plan(input_text, codebase_summary)
        result.artifacts = await self.research_loop.research(result.queries)
        result.iterations_run = self.research_loop.max_iterations
        result.signals = self.signal_extractor.extract(result.artifacts)
        result.signals = self.credibility_engine.score(result.signals)
        result.graph = self.graph_builder.build(result.signals)
        multi_source_signals = [s for s in result.signals if s.source_count > 1]
        result.convergence_reached = len(multi_source_signals) >= 2
        return result

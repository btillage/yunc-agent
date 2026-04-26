"""Research loop: search → scrape → extract → refine → repeat until convergence."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from typing import Any, Protocol

from .query_planner import ResearchQuery


class SearchBackend(Protocol):
    async def search(self, query: str, max_results: int = 5) -> list[dict[str, Any]]:
        ...


class ScraperBackend(Protocol):
    async def scrape(self, url: str) -> str:
        ...


@dataclass
class ResearchArtifact:
    query: ResearchQuery
    source_url: str
    source_title: str
    raw_text: str
    extracted_claims: list[str] = field(default_factory=list)
    confidence: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "query": self.query.to_dict(),
            "source_url": self.source_url,
            "source_title": self.source_title,
            "raw_text": self.raw_text,
            "extracted_claims": self.extracted_claims,
            "confidence": self.confidence,
        }


class MockSearchBackend:
    async def search(self, query: str, max_results: int = 5) -> list[dict[str, Any]]:
        return [
            {
                "url": f"https://example.com/results?q={query.replace(' ', '+')}&i={i}",
                "title": f"Result {i} for {query[:30]}...",
                "snippet": f"This is a mock snippet containing relevant information about {query}.",
            }
            for i in range(min(max_results, 3))
        ]


class MockScraperBackend:
    async def scrape(self, url: str) -> str:
        return f"Mock content from {url}. Contains information relevant to the query."


class ResearchLoop:
    def __init__(
        self,
        search_backend: SearchBackend | None = None,
        scraper_backend: ScraperBackend | None = None,
        max_iterations: int = 3,
        min_new_insights_per_iteration: int = 1,
    ):
        self.search = search_backend or MockSearchBackend()
        self.scraper = scraper_backend or MockScraperBackend()
        self.max_iterations = max_iterations
        self.min_new_insights_per_iteration = min_new_insights_per_iteration

    async def research(self, queries: list[ResearchQuery]) -> list[ResearchArtifact]:
        artifacts: list[ResearchArtifact] = []
        previous_insight_count = 0

        for iteration in range(1, self.max_iterations + 1):
            new_artifacts = await self._run_iteration(queries, iteration)
            artifacts.extend(new_artifacts)

            all_claims = set()
            for a in artifacts:
                all_claims.update(a.extracted_claims)

            new_insights = len(all_claims) - previous_insight_count
            previous_insight_count = len(all_claims)

            if new_insights < self.min_new_insights_per_iteration:
                break

        return artifacts

    async def _run_iteration(self, queries: list[ResearchQuery], iteration: int) -> list[ResearchArtifact]:
        tasks = [self._research_query(q, iteration) for q in queries]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        artifacts: list[ResearchArtifact] = []
        for r in results:
            if isinstance(r, Exception):
                continue
            artifacts.extend(r)
        return artifacts

    async def _research_query(self, query: ResearchQuery, iteration: int) -> list[ResearchArtifact]:
        refined_query = f"{query.query} (iteration {iteration})"
        search_results = await self.search.search(refined_query, max_results=3)

        artifacts: list[ResearchArtifact] = []
        for result in search_results:
            try:
                raw_text = await self.scraper.scrape(result["url"])
            except Exception:
                raw_text = result.get("snippet", "")

            claims = [s.strip() for s in raw_text.split(".") if len(s.strip()) > 20]

            artifact = ResearchArtifact(
                query=query,
                source_url=result["url"],
                source_title=result.get("title", "Unknown"),
                raw_text=raw_text,
                extracted_claims=claims[:5],
                confidence=0.5,
            )
            artifacts.append(artifact)

        return artifacts

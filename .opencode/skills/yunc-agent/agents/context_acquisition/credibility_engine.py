"""Credibility engine: assigns confidence scores to signals."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .signal_extractor import Signal


@dataclass
class CredibilityConfig:
    frequency_weight: float = 0.4
    source_type_weight: float = 0.3
    recency_weight: float = 0.2
    consistency_weight: float = 0.1


class CredibilityEngine:
    TIER_1 = {"arxiv.org", "ieee.org", "acm.org", "rfc-editor.org", "w3.org"}
    TIER_2 = {"github.com", "stackoverflow.com", "docs.", "documentation"}
    TIER_3 = {"blog", "medium.com", "dev.to"}

    def __init__(self, config: CredibilityConfig | None = None):
        self.config = config or CredibilityConfig()

    def score(self, signals: list[Signal]) -> list[Signal]:
        scored = []
        for sig in signals:
            freq_score = min(sig.source_count / 5.0, 1.0)
            source_score = self._source_type_score(sig.sources)
            recency_score = 0.5
            consistency_score = 1.0 if sig.source_count > 1 else 0.5

            confidence = (
                freq_score * self.config.frequency_weight
                + source_score * self.config.source_type_weight
                + recency_score * self.config.recency_weight
                + consistency_score * self.config.consistency_weight
            )

            sig.confidence = round(min(max(confidence, 0.0), 1.0), 3)
            scored.append(sig)
        return scored

    def _source_type_score(self, sources: list[str]) -> float:
        if not sources:
            return 0.0
        scores = []
        for url in sources:
            url_lower = url.lower()
            if any(t in url_lower for t in self.TIER_1):
                scores.append(1.0)
            elif any(t in url_lower for t in self.TIER_2):
                scores.append(0.7)
            elif any(t in url_lower for t in self.TIER_3):
                scores.append(0.4)
            else:
                scores.append(0.5)
        return sum(scores) / len(scores)

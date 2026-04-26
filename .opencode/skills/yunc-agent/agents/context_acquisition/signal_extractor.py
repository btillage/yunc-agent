"""Signal extractor: converts raw artifacts into structured signals."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from .research_loop import ResearchArtifact


@dataclass
class Signal:
    category: str
    text: str
    source_count: int = 0
    sources: list[str] = field(default_factory=list)
    confidence: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "category": self.category,
            "text": self.text,
            "source_count": self.source_count,
            "sources": self.sources,
            "confidence": self.confidence,
        }


class SignalExtractor:
    CONSTRAINT_KEYWORDS = [
        "must", "should", "required", "necessary", "mandatory",
        "limit", "maximum", "minimum", "threshold", "bound",
        "compliance", "regulation", "standard", "RFC",
    ]
    PATTERN_KEYWORDS = [
        "pattern", "common approach", "best practice", "typically",
        "usually", "convention", "idiom", "design",
    ]
    FAILURE_MODE_KEYWORDS = [
        "failure", "crash", "bug", "vulnerability", "CVE",
        "outage", "incident", "post-mortem", "leak", "breach",
        "deadlock", "race condition", "overflow", "timeout",
    ]
    HEURISTIC_KEYWORDS = [
        "heuristic", "rule of thumb", "generally", "often",
        "recommend", "suggest", "consider", "prefer",
    ]

    def extract(self, artifacts: list[ResearchArtifact]) -> list[Signal]:
        signals: list[Signal] = []
        for artifact in artifacts:
            signals.extend(self._extract_from_artifact(artifact))
        return self._deduplicate(signals)

    def _extract_from_artifact(self, artifact: ResearchArtifact) -> list[Signal]:
        signals: list[Signal] = []
        for claim in artifact.extracted_claims:
            category = self._classify(claim)
            signals.append(
                Signal(
                    category=category,
                    text=claim,
                    source_count=1,
                    sources=[artifact.source_url],
                    confidence=artifact.confidence,
                )
            )
        return signals

    def _classify(self, text: str) -> str:
        lower = text.lower()
        scores = {
            "constraint": sum(1 for k in self.CONSTRAINT_KEYWORDS if k in lower),
            "pattern": sum(1 for k in self.PATTERN_KEYWORDS if k in lower),
            "failure_mode": sum(1 for k in self.FAILURE_MODE_KEYWORDS if k in lower),
            "heuristic": sum(1 for k in self.HEURISTIC_KEYWORDS if k in lower),
        }
        best = max(scores, key=scores.get)
        return best if scores[best] > 0 else "heuristic"

    def _deduplicate(self, signals: list[Signal]) -> list[Signal]:
        merged: dict[str, Signal] = {}
        for sig in signals:
            key = self._normalize(sig.text)
            if key in merged:
                existing = merged[key]
                existing.source_count += 1
                existing.sources = list(set(existing.sources + sig.sources))
                existing.confidence = max(existing.confidence, sig.confidence)
            else:
                merged[key] = sig
        return list(merged.values())

    def _normalize(self, text: str) -> str:
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        return " ".join(text.split()[:10])

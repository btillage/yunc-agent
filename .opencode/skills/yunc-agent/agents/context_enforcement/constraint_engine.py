"""Constraint engine: converts soft insights into hard rules."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from agents.context_acquisition.signal_extractor import Signal


@dataclass
class Constraint:
    id: str
    text: str
    constraint_type: str
    severity: str
    source_signals: list[str] = field(default_factory=list)
    testable: bool = False
    rationale: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "text": self.text,
            "constraint_type": self.constraint_type,
            "severity": self.severity,
            "source_signals": self.source_signals,
            "testable": self.testable,
            "rationale": self.rationale,
        }


class ConstraintEngine:
    CATEGORY_MAP = {
        "constraint": "functional",
        "pattern": "functional",
        "failure_mode": "security",
        "heuristic": "non_functional",
    }

    def convert(self, signals: list[Signal]) -> list[Constraint]:
        constraints: list[Constraint] = []
        for sig in signals:
            c = self._signal_to_constraint(sig)
            if c:
                constraints.append(c)
        return constraints

    def _signal_to_constraint(self, signal: Signal) -> Constraint | None:
        constraint_type = self.CATEGORY_MAP.get(signal.category, "functional")
        severity = self._infer_severity(signal)
        testable = self._is_testable(signal.text)

        return Constraint(
            id=f"CON-{hash(signal.text) % 100000:05d}",
            text=signal.text,
            constraint_type=constraint_type,
            severity=severity,
            source_signals=signal.sources,
            testable=testable,
            rationale=f"Derived from {signal.category} signal with confidence {signal.confidence}",
        )

    def _infer_severity(self, signal: Signal) -> str:
        if signal.category == "failure_mode" and signal.confidence > 0.7:
            return "blocker"
        if signal.category == "constraint" and signal.confidence > 0.8:
            return "blocker"
        if signal.confidence > 0.6:
            return "warning"
        return "info"

    def _is_testable(self, text: str) -> bool:
        measurable_terms = [
            "must", "should", "maximum", "minimum", "threshold",
            "latency", "timeout", "rate", "percentage", "count",
            "size", "length", "duration", "frequency",
        ]
        lower = text.lower()
        return any(term in lower for term in measurable_terms)

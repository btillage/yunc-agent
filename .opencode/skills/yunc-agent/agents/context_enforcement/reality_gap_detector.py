"""Reality gap detector: detects missing assumptions, non-testable claims, impossible flows."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .constraint_engine import Constraint


@dataclass
class RealityGap:
    gap_type: str
    description: str
    severity: str
    remediation: str = ""
    related_constraints: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "gap_type": self.gap_type,
            "description": self.description,
            "severity": self.severity,
            "remediation": self.remediation,
            "related_constraints": self.related_constraints,
        }


class RealityGapDetector:
    IMPOSSIBLE_TERMS = [
        "instant", "infinite", "zero latency", "never fails",
        "100% uptime", "unbreakable", "perfect", "flawless",
    ]

    def detect(self, constraints: list[Constraint], original_spec: dict[str, Any]) -> list[RealityGap]:
        gaps: list[RealityGap] = []
        gaps.extend(self._detect_missing_assumptions(constraints, original_spec))
        gaps.extend(self._detect_non_testable_claims(constraints))
        gaps.extend(self._detect_impossible_flows(constraints))
        gaps.extend(self._detect_contradictions(constraints))
        return gaps

    def _detect_missing_assumptions(self, constraints: list[Constraint], spec: dict[str, Any]) -> list[RealityGap]:
        gaps = []
        spec_text = str(spec).lower()
        env_keys = ["environment", "platform", "runtime", "os", "dependencies", "infra"]
        has_env_context = any(k in spec_text for k in env_keys)
        if not has_env_context:
            gaps.append(RealityGap(
                gap_type="missing_assumption",
                description="No environment or runtime assumptions specified.",
                severity="critical",
                remediation="Add environment assumptions: OS, language version, dependencies, infra.",
            ))

        data_keys = ["input", "data", "schema", "payload", "format"]
        has_data_context = any(k in spec_text for k in data_keys)
        if not has_data_context:
            gaps.append(RealityGap(
                gap_type="missing_assumption",
                description="No input data assumptions or schema specified.",
                severity="high",
                remediation="Add input schema, validation rules, and data boundaries.",
            ))
        return gaps

    def _detect_non_testable_claims(self, constraints: list[Constraint]) -> list[RealityGap]:
        gaps = []
        for c in constraints:
            if not c.testable and c.severity == "blocker":
                gaps.append(RealityGap(
                    gap_type="non_testable",
                    description=f"Blocker constraint '{c.id}' is not testable: {c.text}",
                    severity="high",
                    remediation="Rewrite with measurable criteria or decompose into testable sub-constraints.",
                    related_constraints=[c.id],
                ))
        return gaps

    def _detect_impossible_flows(self, constraints: list[Constraint]) -> list[RealityGap]:
        gaps = []
        for c in constraints:
            lower = c.text.lower()
            for term in self.IMPOSSIBLE_TERMS:
                if term in lower:
                    gaps.append(RealityGap(
                        gap_type="impossible_flow",
                        description=f"Constraint '{c.id}' contains physically impossible requirement: '{term}'",
                        severity="critical",
                        remediation=f"Replace '{term}' with achievable, measurable bound.",
                        related_constraints=[c.id],
                    ))
        return gaps

    def _detect_contradictions(self, constraints: list[Constraint]) -> list[RealityGap]:
        gaps = []
        for i, c1 in enumerate(constraints):
            for c2 in constraints[i+1:]:
                if self._are_contradictory(c1, c2):
                    gaps.append(RealityGap(
                        gap_type="contradiction",
                        description=f"Constraints '{c1.id}' and '{c2.id}' appear contradictory.",
                        severity="critical",
                        remediation="Resolve contradiction or add conditional scope to each constraint.",
                        related_constraints=[c1.id, c2.id],
                    ))
        return gaps

    def _are_contradictory(self, c1: Constraint, c2: Constraint) -> bool:
        opposites = [("must", "must not"), ("always", "never"), ("all", "none"), ("minimum", "maximum")]
        for a, b in opposites:
            if a in c1.text.lower() and b in c2.text.lower():
                words1 = set(c1.text.lower().split())
                words2 = set(c2.text.lower().split())
                shared = words1 & words2 - {"the", "a", "an", "to", "of", "and", "or", "in", "on", "at"}
                if len(shared) >= 2:
                    return True
        return False

"""Adversarial generator: generates edge cases, failure scenarios, misuse patterns."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .constraint_engine import Constraint


@dataclass
class AdversarialCase:
    case_type: str
    title: str
    description: str
    trigger: str
    expected_failure: str
    mitigation_constraint_id: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "case_type": self.case_type,
            "title": self.title,
            "description": self.description,
            "trigger": self.trigger,
            "expected_failure": self.expected_failure,
            "mitigation_constraint_id": self.mitigation_constraint_id,
        }


class AdversarialGenerator:
    def generate(self, constraints: list[Constraint], spec: dict[str, Any]) -> list[AdversarialCase]:
        cases: list[AdversarialCase] = []
        cases.extend(self._generate_edge_cases(constraints, spec))
        cases.extend(self._generate_failure_scenarios(constraints, spec))
        cases.extend(self._generate_misuse_patterns(constraints, spec))
        return cases

    def _generate_edge_cases(self, constraints: list[Constraint], spec: dict[str, Any]) -> list[AdversarialCase]:
        return [
            AdversarialCase(
                case_type="edge_case",
                title="Empty input",
                description="System receives zero-length or null input.",
                trigger="Input is None, '', [], or {}",
                expected_failure="NullPointerException, IndexError, or silent swallowing.",
            ),
            AdversarialCase(
                case_type="edge_case",
                title="Maximum boundary",
                description="Input at declared maximum boundary.",
                trigger="Input size == max allowed",
                expected_failure="Off-by-one overflow or buffer exhaustion.",
            ),
            AdversarialCase(
                case_type="edge_case",
                title="Unicode and special characters",
                description="Input contains non-ASCII, control characters, or emoji.",
                trigger="String with \\x00, \\n, emoji, or RTL text",
                expected_failure="Encoding errors, truncation, or display corruption.",
            ),
        ]

    def _generate_failure_scenarios(self, constraints: list[Constraint], spec: dict[str, Any]) -> list[AdversarialCase]:
        return [
            AdversarialCase(
                case_type="failure_scenario",
                title="Dependency unavailable",
                description="A required external service or library is down.",
                trigger="Network timeout, DNS failure, or library missing",
                expected_failure="Unhandled exception, infinite retry, or cascading failure.",
            ),
            AdversarialCase(
                case_type="failure_scenario",
                title="Resource exhaustion",
                description="Disk, memory, or CPU limits reached.",
                trigger="Large input, many concurrent requests, or memory leak",
                expected_failure="OOM kill, thrashing, or silent data loss.",
            ),
        ]

    def _generate_misuse_patterns(self, constraints: list[Constraint], spec: dict[str, Any]) -> list[AdversarialCase]:
        return [
            AdversarialCase(
                case_type="misuse_pattern",
                title="Unexpected call sequence",
                description="Methods called in order that violates internal state assumptions.",
                trigger="init() skipped before process()",
                expected_failure="Corrupted state, race condition, or invalid output.",
            ),
            AdversarialCase(
                case_type="misuse_pattern",
                title="Type confusion",
                description="Wrong type passed where another is expected.",
                trigger="Pass dict where list expected, or string where int expected",
                expected_failure="Runtime TypeError, deserialization failure, or logic bug.",
            ),
        ]

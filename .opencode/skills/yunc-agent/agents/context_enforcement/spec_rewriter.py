"""Spec rewriter: outputs augmented spec with constraints, test cases, refusal conditions."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from .constraint_engine import Constraint
from .reality_gap_detector import RealityGap
from .adversarial_generator import AdversarialCase


@dataclass
class ValidatedSpec:
    augmented_spec: dict[str, Any] = field(default_factory=dict)
    constraints: list[Constraint] = field(default_factory=list)
    test_cases: list[dict[str, Any]] = field(default_factory=list)
    refusal_conditions: list[str] = field(default_factory=list)
    gaps: list[RealityGap] = field(default_factory=list)
    adversarial_cases: list[AdversarialCase] = field(default_factory=list)
    valid: bool = False
    refusal_reason: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "augmented_spec": self.augmented_spec,
            "constraints": [c.to_dict() for c in self.constraints],
            "test_cases": self.test_cases,
            "refusal_conditions": self.refusal_conditions,
            "gaps": [g.to_dict() for g in self.gaps],
            "adversarial_cases": [a.to_dict() for a in self.adversarial_cases],
            "valid": self.valid,
            "refusal_reason": self.refusal_reason,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, default=str)


class SpecRewriter:
    def rewrite(
        self,
        original_spec: dict[str, Any],
        constraints: list[Constraint],
        gaps: list[RealityGap],
        adversarial_cases: list[AdversarialCase],
    ) -> ValidatedSpec:
        result = ValidatedSpec()
        result.augmented_spec = dict(original_spec)
        result.constraints = constraints
        result.gaps = gaps
        result.adversarial_cases = adversarial_cases

        # Build test cases from constraints and adversarial cases
        result.test_cases = self._build_test_cases(constraints, adversarial_cases)

        # Build refusal conditions
        result.refusal_conditions = self._build_refusal_conditions(constraints, gaps)

        # Determine validity
        critical_gaps = [g for g in gaps if g.severity == "critical"]
        if critical_gaps:
            result.valid = False
            result.refusal_reason = f"Critical reality gaps detected: {len(critical_gaps)}"
        elif not constraints:
            result.valid = False
            result.refusal_reason = "No constraints extracted from context."
        else:
            result.valid = True

        return result

    def _build_test_cases(self, constraints: list[Constraint], adversarial_cases: list[AdversarialCase]) -> list[dict[str, Any]]:
        tests = []
        for c in constraints:
            if c.testable:
                tests.append({
                    "id": f"TEST-{c.id}",
                    "description": f"Verify constraint: {c.text}",
                    "type": "constraint",
                    "source_constraint": c.id,
                })
        for a in adversarial_cases:
            tests.append({
                "id": f"TEST-ADV-{hash(a.title) % 100000:05d}",
                "description": a.description,
                "type": a.case_type,
                "trigger": a.trigger,
                "expected_failure": a.expected_failure,
            })
        return tests

    def _build_refusal_conditions(self, constraints: list[Constraint], gaps: list[RealityGap]) -> list[str]:
        conditions = [
            "Execution refused if constraints are missing.",
            "Execution refused if failure modes are not documented.",
            "Execution refused if environment assumptions are unspecified.",
        ]
        for g in gaps:
            if g.gap_type == "missing_assumption":
                conditions.append(f"Refuse if {g.description} remains unaddressed.")
        return conditions

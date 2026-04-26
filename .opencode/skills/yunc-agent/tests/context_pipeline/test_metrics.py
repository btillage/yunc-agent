"""Test metrics computation utilities."""

from __future__ import annotations

import json
import os
import sys
import unittest
from typing import Any

_SKILL_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "..")
if _SKILL_DIR not in sys.path:
    sys.path.insert(0, _SKILL_DIR)

from agents.context_acquisition.signal_extractor import Signal
from agents.context_enforcement.constraint_engine import ConstraintEngine
from agents.context_enforcement.reality_gap_detector import RealityGapDetector
from agents.context_enforcement.spec_rewriter import SpecRewriter


class MetricsCalculator:
    @staticmethod
    def constraint_coverage(signals: list[Signal], constraints: list[Any]) -> float:
        if not signals:
            return 0.0
        return len(constraints) / len(signals)

    @staticmethod
    def failure_detection_rate(constraints: list[Any], gaps: list[Any]) -> float:
        if not constraints:
            return 0.0
        failure_gaps = [g for g in gaps if g.gap_type in ("impossible_flow", "contradiction")]
        return len(failure_gaps) / len(constraints)

    @staticmethod
    def redundancy_score(total_artifacts: int, unique_signals: int) -> float:
        if total_artifacts == 0:
            return 0.0
        return 1 - (unique_signals / total_artifacts)

    @staticmethod
    def refusal_accuracy(invalid_specs_tested: int, correctly_refused: int) -> float:
        if invalid_specs_tested == 0:
            return 0.0
        return correctly_refused / invalid_specs_tested


class TestMetricsCalculator(unittest.TestCase):
    def test_constraint_coverage(self):
        signals = [Signal(category="constraint", text="A"), Signal(category="pattern", text="B"), Signal(category="heuristic", text="C")]
        constraints = [{}, {}]
        self.assertAlmostEqual(MetricsCalculator.constraint_coverage(signals, constraints), 2 / 3)

    def test_failure_detection_rate(self):
        from agents.context_enforcement.constraint_engine import Constraint
        from agents.context_enforcement.reality_gap_detector import RealityGap
        constraints = [Constraint(id="C1", text="Test", constraint_type="functional", severity="blocker")]
        gaps = [RealityGap(gap_type="impossible_flow", description="Impossible", severity="critical")]
        self.assertAlmostEqual(MetricsCalculator.failure_detection_rate(constraints, gaps), 1.0)

    def test_redundancy_score(self):
        self.assertAlmostEqual(MetricsCalculator.redundancy_score(10, 7), 0.3)

    def test_refusal_accuracy(self):
        self.assertAlmostEqual(MetricsCalculator.refusal_accuracy(10, 9), 0.9)


if __name__ == "__main__":
    unittest.main()

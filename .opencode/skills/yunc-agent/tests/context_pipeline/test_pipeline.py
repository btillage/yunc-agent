"""Test harness for the context pipeline."""

from __future__ import annotations

import json
import os
import sys
import unittest
from typing import Any

_SKILL_DIR = os.path.join(os.path.dirname(__file__), "..", "..")
if _SKILL_DIR not in sys.path:
    sys.path.insert(0, _SKILL_DIR)

from agents.context_acquisition.agent import ContextAcquisitionAgent
from agents.context_acquisition.query_planner import QueryPlanner
from agents.context_acquisition.signal_extractor import Signal
from agents.context_enforcement.agent import ContextEnforcementAgent
from agents.context_enforcement.constraint_engine import ConstraintEngine
from agents.context_enforcement.reality_gap_detector import RealityGapDetector
from agents.context_enforcement.adversarial_generator import AdversarialGenerator
from agents.context_enforcement.spec_rewriter import SpecRewriter


class TestQueryPlanner(unittest.TestCase):
    def test_generates_multi_axis_queries(self):
        planner = QueryPlanner()
        queries = planner.plan("build a REST API for payments")
        axes = {q.axis.value for q in queries}
        self.assertIn("technical", axes)
        self.assertIn("failure-based", axes)
        self.assertTrue(len(queries) <= planner.max_queries_total)

    def test_prioritizes_failure_and_technical(self):
        planner = QueryPlanner()
        queries = planner.plan("build a REST API for payments")
        top = queries[0]
        self.assertIn(top.axis.value, {"technical", "failure-based", "operational"})


class TestSignalExtractor(unittest.TestCase):
    def test_classifies_constraints(self):
        from agents.context_acquisition.research_loop import ResearchArtifact
        from agents.context_acquisition.query_planner import ResearchQuery, QueryAxis
        extractor = __import__("agents.context_acquisition.signal_extractor", fromlist=["SignalExtractor"]).SignalExtractor()
        artifact = ResearchArtifact(
            query=ResearchQuery(axis=QueryAxis.TECHNICAL, query="test", rationale="test"),
            source_url="http://example.com",
            source_title="Test",
            raw_text="You must use HTTPS. This is a requirement.",
            extracted_claims=["You must use HTTPS. This is a requirement."],
        )
        signals = extractor.extract([artifact])
        self.assertTrue(any(s.category == "constraint" for s in signals))


class TestConstraintEngine(unittest.TestCase):
    def test_converts_signals_to_constraints(self):
        engine = ConstraintEngine()
        signals = [
            Signal(category="constraint", text="Must use TLS 1.3", confidence=0.9),
            Signal(category="failure_mode", text="Buffer overflow in parser", confidence=0.8),
        ]
        constraints = engine.convert(signals)
        self.assertEqual(len(constraints), 2)
        self.assertTrue(any(c.constraint_type == "security" for c in constraints))

    def test_detects_testable_constraints(self):
        engine = ConstraintEngine()
        signals = [Signal(category="constraint", text="Timeout must be under 5 seconds", confidence=0.9)]
        constraints = engine.convert(signals)
        self.assertTrue(constraints[0].testable)


class TestRealityGapDetector(unittest.TestCase):
    def test_detects_missing_assumptions(self):
        detector = RealityGapDetector()
        constraints = []
        spec = {"task": "build api"}
        gaps = detector.detect(constraints, spec)
        self.assertTrue(any(g.gap_type == "missing_assumption" for g in gaps))

    def test_detects_impossible_flows(self):
        detector = RealityGapDetector()
        from agents.context_enforcement.constraint_engine import Constraint
        constraints = [Constraint(id="C1", text="Must have zero latency", constraint_type="functional", severity="blocker")]
        gaps = detector.detect(constraints, {})
        self.assertTrue(any(g.gap_type == "impossible_flow" for g in gaps))


class TestAdversarialGenerator(unittest.TestCase):
    def test_generates_edge_cases(self):
        gen = AdversarialGenerator()
        cases = gen.generate([], {})
        self.assertTrue(any(c.case_type == "edge_case" for c in cases))

    def test_generates_failure_scenarios(self):
        gen = AdversarialGenerator()
        cases = gen.generate([], {})
        self.assertTrue(any(c.case_type == "failure_scenario" for c in cases))


class TestSpecRewriter(unittest.TestCase):
    def test_refuses_on_critical_gaps(self):
        rewriter = SpecRewriter()
        from agents.context_enforcement.reality_gap_detector import RealityGap
        gaps = [RealityGap(gap_type="missing_assumption", description="No env", severity="critical", remediation="Add env")]
        validated = rewriter.rewrite({}, [], gaps, [])
        self.assertFalse(validated.valid)
        self.assertTrue(len(validated.refusal_conditions) > 0)

    def test_passes_with_constraints_and_no_critical_gaps(self):
        rewriter = SpecRewriter()
        from agents.context_enforcement.constraint_engine import Constraint
        constraints = [Constraint(id="C1", text="Must use HTTPS", constraint_type="security", severity="blocker", testable=True)]
        validated = rewriter.rewrite({}, constraints, [], [])
        self.assertTrue(validated.valid)
        self.assertTrue(len(validated.test_cases) > 0)


class TestPipelineMetrics(unittest.TestCase):
    def test_constraint_coverage_metric(self):
        """Constraint Coverage: % of assumptions converted to constraints."""
        engine = ConstraintEngine()
        signals = [
            Signal(category="constraint", text="Assumption A", confidence=0.9),
            Signal(category="pattern", text="Pattern B", confidence=0.8),
            Signal(category="heuristic", text="Heuristic C", confidence=0.7),
        ]
        constraints = engine.convert(signals)
        coverage = len(constraints) / len(signals)
        self.assertGreaterEqual(coverage, 0.5)

    def test_failure_detection_rate(self):
        """Failure Detection Rate: % of real-world issues caught pre-execution."""
        detector = RealityGapDetector()
        from agents.context_enforcement.constraint_engine import Constraint
        constraints = [
            Constraint(id="C1", text="Must have zero latency", constraint_type="functional", severity="blocker"),
            Constraint(id="C2", text="Must be unbreakable", constraint_type="security", severity="blocker"),
        ]
        gaps = detector.detect(constraints, {})
        detected_failures = len([g for g in gaps if g.gap_type == "impossible_flow"])
        self.assertEqual(detected_failures, 2)

    def test_redundancy_score(self):
        """Redundancy Score: duplicate vs unique insights."""
        from agents.context_acquisition.signal_extractor import SignalExtractor
        extractor = SignalExtractor()
        from agents.context_acquisition.research_loop import ResearchArtifact
        from agents.context_acquisition.query_planner import ResearchQuery, QueryAxis
        q = ResearchQuery(axis=QueryAxis.TECHNICAL, query="test", rationale="test")
        artifacts = [
            ResearchArtifact(query=q, source_url="http://a.com", source_title="A", raw_text="", extracted_claims=["Use HTTPS"]),
            ResearchArtifact(query=q, source_url="http://b.com", source_title="B", raw_text="", extracted_claims=["Use HTTPS"]),
            ResearchArtifact(query=q, source_url="http://c.com", source_title="C", raw_text="", extracted_claims=["Validate input"]),
        ]
        signals = extractor.extract(artifacts)
        unique = len(signals)
        total = len(artifacts)
        redundancy = 1 - (unique / total)
        self.assertGreater(redundancy, 0)

    def test_execution_refusal_accuracy(self):
        """Execution Refusal Accuracy: % of invalid specs correctly rejected."""
        rewriter = SpecRewriter()
        from agents.context_enforcement.reality_gap_detector import RealityGap
        gaps = [RealityGap(gap_type="missing_assumption", description="No env", severity="critical", remediation="Add env")]
        validated = rewriter.rewrite({}, [], gaps, [])
        self.assertFalse(validated.valid)


if __name__ == "__main__":
    unittest.main()

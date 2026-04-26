"""CEA orchestrator: composes all CEA submodules into a callable pipeline."""

from __future__ import annotations

from typing import Any

from .constraint_engine import ConstraintEngine
from .reality_gap_detector import RealityGapDetector
from .adversarial_generator import AdversarialGenerator
from .spec_rewriter import SpecRewriter, ValidatedSpec
from agents.context_acquisition.signal_extractor import Signal


class ContextEnforcementAgent:
    def __init__(
        self,
        constraint_engine: ConstraintEngine | None = None,
        gap_detector: RealityGapDetector | None = None,
        adversarial_generator: AdversarialGenerator | None = None,
        spec_rewriter: SpecRewriter | None = None,
    ):
        self.constraint_engine = constraint_engine or ConstraintEngine()
        self.gap_detector = gap_detector or RealityGapDetector()
        self.adversarial_generator = adversarial_generator or AdversarialGenerator()
        self.spec_rewriter = spec_rewriter or SpecRewriter()

    def enforce(self, signals: list[Signal], original_spec: dict[str, Any]) -> ValidatedSpec:
        constraints = self.constraint_engine.convert(signals)
        gaps = self.gap_detector.detect(constraints, original_spec)
        adversarial_cases = self.adversarial_generator.generate(constraints, original_spec)
        validated = self.spec_rewriter.rewrite(original_spec, constraints, gaps, adversarial_cases)
        return validated

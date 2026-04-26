"""Execution agent: validated loop that gates execution on CAA + CEA."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from agents.context_acquisition.agent import ContextAcquisitionAgent
from agents.context_enforcement.agent import ContextEnforcementAgent
from memory.context_memory import ContextMemory


@dataclass
class ExecutionResult:
    task: str
    status: str = "refused"  # "allowed" or "refused"
    caa_result: dict[str, Any] | None = None
    cea_result: dict[str, Any] | None = None
    refusal_reason: str = ""
    required_context: list[str] = field(default_factory=list)
    execution_notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "task": self.task,
            "caa_result": self.caa_result,
            "cea_result": self.cea_result,
            "refusal_reason": self.refusal_reason,
            "required_context": self.required_context,
            "execution_notes": self.execution_notes,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, default=str)


class ValidatedExecutionLoop:
    """Execution loop gated by context acquisition and enforcement."""

    def __init__(
        self,
        caa: ContextAcquisitionAgent | None = None,
        cea: ContextEnforcementAgent | None = None,
        memory: ContextMemory | None = None,
        min_confidence_threshold: float = 0.3,
        require_convergence: bool = True,
    ):
        self.caa = caa or ContextAcquisitionAgent()
        self.cea = cea or ContextEnforcementAgent()
        self.memory = memory or ContextMemory()
        self.min_confidence_threshold = min_confidence_threshold
        self.require_convergence = require_convergence

    async def run(self, task: str, spec: dict[str, Any] | None = None) -> ExecutionResult:
        result = ExecutionResult(task=task)
        original_spec = spec or {"task": task}

        # Phase 1: Context Acquisition
        caa_result = await self.caa.run(task)
        result.caa_result = caa_result.to_dict()

        # Validate CAA output
        if not caa_result.signals:
            result.status = "refused"
            result.refusal_reason = "Missing real-world constraints"
            result.required_context = ["No signals extracted from research. Increase research depth or provide more specific task description."]
            self._record_refusal(result)
            return result

        avg_confidence = sum(s.confidence for s in caa_result.signals) / len(caa_result.signals) if caa_result.signals else 0
        if avg_confidence < self.min_confidence_threshold:
            result.status = "refused"
            result.refusal_reason = "Low confidence signals"
            result.required_context = [
                f"Average signal confidence {avg_confidence:.2f} below threshold {self.min_confidence_threshold}.",
                "Provide more specific constraints or environment assumptions.",
            ]
            self._record_refusal(result)
            return result

        if self.require_convergence and not caa_result.convergence_reached:
            result.status = "refused"
            result.refusal_reason = "Insufficient research depth"
            result.required_context = ["Research did not converge. Run additional iterations or refine queries."]
            self._record_refusal(result)
            return result

        # Phase 2: Context Enforcement
        validated = self.cea.enforce(caa_result.signals, original_spec)
        result.cea_result = validated.to_dict()

        if not validated.valid:
            result.status = "refused"
            result.refusal_reason = validated.refusal_reason
            result.required_context = [g.remediation for g in validated.gaps if g.severity == "critical"]
            self._record_refusal(result)
            return result

        # Phase 3: Execution (placeholder for actual execution agent)
        result.status = "allowed"
        result.execution_notes = (
            f"Task passed context validation. {len(validated.constraints)} constraints enforced. "
            f"{len(validated.test_cases)} test cases generated. "
            f"{len(validated.adversarial_cases)} adversarial cases documented."
        )

        # Phase 4: Record success to memory
        self.memory.record_execution(
            task=task,
            constraints=[c.to_dict() for c in validated.constraints],
            success=True,
        )

        return result

    def _record_refusal(self, result: ExecutionResult) -> None:
        self.memory.record_execution(
            task=result.task,
            constraints=[],
            success=False,
            refusal_reason=result.refusal_reason,
        )

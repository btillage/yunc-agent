"""Context memory: stores constraints, failures, validated patterns for feedback loops."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


MEMORY_PATH = os.path.join(os.path.dirname(__file__), "..", "memory", "context_memory.json")


@dataclass
class MemoryEntry:
    timestamp: str
    task: str
    constraints: list[dict[str, Any]]
    success: bool
    refusal_reason: str = ""
    failures: list[str] = field(default_factory=list)
    validated_patterns: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "timestamp": self.timestamp,
            "task": self.task,
            "constraints": self.constraints,
            "success": self.success,
            "refusal_reason": self.refusal_reason,
            "failures": self.failures,
            "validated_patterns": self.validated_patterns,
        }


class ContextMemory:
    def __init__(self, path: str | None = None):
        self.path = path or MEMORY_PATH
        self._ensure_file()

    def _ensure_file(self) -> None:
        if not os.path.exists(self.path):
            os.makedirs(os.path.dirname(self.path), exist_ok=True)
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump({"entries": [], "constraint_frequency": {}, "pattern_frequency": {}}, f, indent=2)

    def load(self) -> dict[str, Any]:
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self, data: dict[str, Any]) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, default=str)

    def record_execution(
        self,
        task: str,
        constraints: list[dict[str, Any]],
        success: bool,
        refusal_reason: str = "",
        failures: list[str] | None = None,
        validated_patterns: list[str] | None = None,
    ) -> None:
        data = self.load()
        entry = MemoryEntry(
            timestamp=datetime.now(timezone.utc).isoformat(),
            task=task,
            constraints=constraints,
            success=success,
            refusal_reason=refusal_reason,
            failures=failures or [],
            validated_patterns=validated_patterns or [],
        )
        data["entries"].append(entry.to_dict())

        # Update frequency maps
        for c in constraints:
            text = c.get("text", "")
            data["constraint_frequency"][text] = data["constraint_frequency"].get(text, 0) + 1
        for p in (validated_patterns or []):
            data["pattern_frequency"][p] = data["pattern_frequency"].get(p, 0) + 1

        self.save(data)

    def get_frequent_constraints(self, min_count: int = 2) -> list[str]:
        data = self.load()
        return [k for k, v in data["constraint_frequency"].items() if v >= min_count]

    def get_frequent_patterns(self, min_count: int = 2) -> list[str]:
        data = self.load()
        return [k for k, v in data["pattern_frequency"].items() if v >= min_count]

    def get_failures(self) -> list[dict[str, Any]]:
        data = self.load()
        return [e for e in data["entries"] if not e["success"]]

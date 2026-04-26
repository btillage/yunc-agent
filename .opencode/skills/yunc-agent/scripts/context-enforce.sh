#!/usr/bin/env bash
# context-enforce.sh — Wrapper to run Context Enforcement Agent
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
SPEC_PATH="${1:-}"

if [ -z "$SPEC_PATH" ] || [ ! -f "$SPEC_PATH" ]; then
    echo '{"error": "Spec file not found"}' >&2
    exit 1
fi

python3 - <<PY
import sys, os, json
sys.path.insert(0, "$SKILL_DIR")
from agents.context_enforcement.agent import ContextEnforcementAgent
from agents.context_acquisition.signal_extractor import Signal

spec_path = """$SPEC_PATH"""
with open(spec_path, "r", encoding="utf-8") as f:
    spec = json.load(f)

signals = []
for s in spec.get("signals", []):
    signals.append(Signal(
        category=s.get("category", "heuristic"),
        text=s.get("text", ""),
        source_count=s.get("source_count", 0),
        sources=s.get("sources", []),
        confidence=s.get("confidence", 0.0),
    ))

agent = ContextEnforcementAgent()
validated = agent.enforce(signals, spec)
print(validated.to_json())
PY

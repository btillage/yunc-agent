#!/usr/bin/env bash
# run-validated.sh — Wrapper to run validated execution loop
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TASK="${1:-}"
SPEC_PATH="${2:-}"

if [ -z "$TASK" ]; then
    echo '{"error": "No task provided"}' >&2
    exit 1
fi

python3 - <<PY
import sys, os, asyncio, json
sys.path.insert(0, "$SKILL_DIR")
from agents.execution.validated_loop import ValidatedExecutionLoop

async def main():
    loop = ValidatedExecutionLoop()
    spec = None
    spec_path = """$SPEC_PATH"""
    if spec_path and os.path.isfile(spec_path):
        with open(spec_path, "r", encoding="utf-8") as f:
            spec = json.load(f)
    result = await loop.run("""$TASK""", spec)
    print(result.to_json())

asyncio.run(main())
PY

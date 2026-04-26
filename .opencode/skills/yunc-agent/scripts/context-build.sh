#!/usr/bin/env bash
# context-build.sh — Wrapper to run Context Acquisition Agent
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
INPUT="${1:-}"

if [ -z "$INPUT" ]; then
    echo '{"error": "No input provided"}' >&2
    exit 1
fi

python3 - <<PY
import sys, os, asyncio, json
sys.path.insert(0, "$SKILL_DIR")
from agents.context_acquisition.agent import ContextAcquisitionAgent

async def main():
    agent = ContextAcquisitionAgent()
    summary = None
    input_val = """$INPUT"""
    if os.path.isdir(input_val):
        summary = {"type": "repo", "path": input_val}
        input_text = f"Analyze repo at {input_val}"
    else:
        input_text = input_val
    result = await agent.run(input_text, codebase_summary=summary)
    print(result.to_json())

asyncio.run(main())
PY

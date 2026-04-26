"""Standalone CLI entry point for yunc-agent Reality-Aligned System.

Usage:
    python yunc.py context:build "<idea or repo path>"
    python yunc.py context:enforce <spec.json>
    python yunc.py run:validated "<task>"
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys

# Ensure modules are on path (repo root first, then skill dir)
_REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
_SKILL_DIR = os.path.join(_REPO_ROOT, ".opencode", "skills", "yunc-agent")
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)
if _SKILL_DIR not in sys.path:
    sys.path.insert(0, _SKILL_DIR)

from agents.context_acquisition.agent import ContextAcquisitionAgent
from agents.context_enforcement.agent import ContextEnforcementAgent
from agents.execution.validated_loop import ValidatedExecutionLoop
from memory.context_memory import ContextMemory


def _load_spec(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


async def cmd_context_build(args: argparse.Namespace) -> None:
    agent = ContextAcquisitionAgent()
    summary = None
    if os.path.isdir(args.input):
        summary = {"type": "repo", "path": args.input}
        input_text = f"Analyze repo at {args.input}"
    else:
        input_text = args.input
    result = await agent.run(input_text, codebase_summary=summary)
    print(result.to_json())


async def cmd_context_enforce(args: argparse.Namespace) -> None:
    spec = _load_spec(args.spec_path)
    signals = spec.get("signals", [])
    from agents.context_acquisition.signal_extractor import Signal
    signal_objects = [Signal.from_dict(s) if hasattr(Signal, 'from_dict') else Signal(**s) for s in signals]
    # Fallback since Signal may not have from_dict
    signal_objects = []
    for s in signals:
        signal_objects.append(Signal(
            category=s.get("category", "heuristic"),
            text=s.get("text", ""),
            source_count=s.get("source_count", 0),
            sources=s.get("sources", []),
            confidence=s.get("confidence", 0.0),
        ))
    agent = ContextEnforcementAgent()
    validated = agent.enforce(signal_objects, spec)
    print(validated.to_json())


async def cmd_run_validated(args: argparse.Namespace) -> None:
    loop = ValidatedExecutionLoop()
    spec = _load_spec(args.spec) if args.spec else None
    result = await loop.run(args.task, spec)
    print(result.to_json())


async def main_async() -> int:
    parser = argparse.ArgumentParser(description="yunc-agent: Reality-Aligned Agent System")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_build = subparsers.add_parser("context:build", help="Build context from repo or idea")
    p_build.add_argument("input", help="Repository path or idea description")
    p_build.set_defaults(func=cmd_context_build)

    p_enforce = subparsers.add_parser("context:enforce", help="Enforce constraints on a spec")
    p_enforce.add_argument("spec_path", help="Path to spec JSON file")
    p_enforce.set_defaults(func=cmd_context_enforce)

    p_run = subparsers.add_parser("run:validated", help="Run a validated task")
    p_run.add_argument("task", help="Task description")
    p_run.add_argument("--spec", default=None, help="Optional spec JSON file")
    p_run.set_defaults(func=cmd_run_validated)

    args = parser.parse_args()
    await args.func(args)
    return 0


def main() -> int:
    return asyncio.run(main_async())


if __name__ == "__main__":
    sys.exit(main())

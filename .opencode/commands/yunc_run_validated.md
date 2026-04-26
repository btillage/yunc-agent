---
name: yunc_run_validated
description: |
  Execute a task only after passing Context Acquisition and Context Enforcement validation.
  Trigger phrases: "run validated", "execute with context", "safe run", "validated execution".
  Gates execution on real-world constraints; refuses underspecified tasks.
tools:
  - bash
  - read
  - edit
  - write
  - glob
  - grep
context: fork
disable-model-invocation: false
---

# /yunc_run_validated

Run the full validated execution pipeline: CAA → CEA → Execute (or Refuse).

## Usage

```
/yunc_run_validated
Task: <what you want to build or improve>
Spec: <optional path to spec.json>
```

## What It Does

1. **Context Acquisition** — Runs CAA on the task to gather real-world context.
2. **Context Enforcement** — Runs CEA to validate constraints and detect gaps.
3. **Validation Gate** —
   - IF valid → proceed to execution agent (plan/develop/test/debug/security/ship/learn)
   - IF invalid → refuse and return missing context requirements
4. **Execution** — Delegates to the standard SDLC loop with constraints injected.
5. **Memory** — Records constraints, failures, and patterns to `memory/context_memory.json`.

## Output

Structured JSON conforming to `schemas/execution_result.json`.
If refused, conforms to `schemas/refusal.json`.

## Rules

- NEVER execute without passing CEA validation.
- If refused, the response must include `status: REFUSED`, `reason`, and `required_context`.
- All execution must be preceded by documented constraints, failure modes, and environment assumptions.
- Feedback from execution feeds back into query planning and constraint scoring.

---
name: yunc_debug
description: |
  Hunt bugs and fix errors using the scientific method.
  Trigger phrases: "hunt bugs", "fix errors", "debug this", "find issue", "what broke", "trace this bug", "root cause analysis".
  Iteratively forms hypotheses, tests them, and converges on root cause with evidence.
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

# /yunc_debug

Scientific-method bug hunting. Doesn't stop at one bug — hunts root causes with evidence.

## Usage

```
/yunc_debug
Symptom: <what is wrong>
Scope: <files or directories>
Iterations: <N, or blank for unbounded>
--fix: <auto-switch to fix mode after hunting>
```

## What It Does

1. **Gather Symptoms** — Error messages, stack traces, user reports.
2. **Recon** — Map error surface. Read stack trace files. Check `git log` for recent changes.
3. **Hypothesize** — Specific, testable hypothesis.
4. **Test** — ONE minimal change to prove/disprove.
5. **Classify** — Confirmed, Disproven, or Inconclusive.
6. **Log** — Record hypothesis, evidence, classification.
7. **Repeat** — Use 7 techniques (binary search, differential, minimal reproduction, trace, pattern, backwards, rubber duck).

## Rules

- One hypothesis per iteration.
- Every finding requires code evidence (file:line + reproduction).
- Do not fix until root cause confirmed.
- If trivial fix (< 10 lines), apply directly. If complex, create task for `/yunc_develop`.
- Read `references/04-debug-protocol.md` for full workflow.

## Flags

| Flag | Purpose |
|---|---|
| `--fix` | After hunting, auto-switch to fix mode |
| `--scope <glob>` | Limit investigation scope |
| `--severity <level>` | Minimum severity to report |

---
name: yunc_develop
description: |
  Implement code with Test-Driven Development.
  Trigger phrases: "write code", "implement feature", "build this", "develop this", "code this up", "add functionality".
  Picks tasks from plan or user input and implements them one change at a time with verification.
tools:
  - bash
  - read
  - edit
  - write
  - glob
context: inline
disable-model-invocation: false
---

# /yunc_develop

Implement features or refactor code with autonomous iteration.

## Usage

```
/yunc_develop
Task: <what to implement>
Iterations: <N, or blank for unbounded>
Guard: <optional safety command>
```

## What It Does

1. **Read Task** — From `plan/{latest}/tasks.md` or user input.
2. **Read Context** — All files the task will modify or depend on.
3. **Detect Stack** — Runs `scripts/detect-stack.sh` for language and conventions.
4. **Write Tests First** — If feature, write failing test. If refactor, ensure existing tests pass.
5. **Implement** — ONE focused change. Follow existing style.
6. **Commit** — `git commit -m "experiment: develop - <description>"`
7. **Verify** — Run detected verify command.
8. **Decide** — Improved? Keep. Worse? Revert. Same? Keep if simpler.
9. **Log** — Append to `yunc-log.tsv`.
10. **Repeat** — Until task complete or iteration limit reached.

## Rules

- ONE change per iteration.
- Never modify test files to make them pass.
- Follow existing naming conventions, import order, and formatting.
- Read `references/02-develop-protocol.md` for full workflow.

---
name: yunc_agent
description: |
  Run the full autonomous SDLC cycle across all phases.
  Trigger phrases: "run yunc", "full sdlc cycle", "optimize everything", "do it all", "complete development cycle".
  This command orchestrates Plan → Develop → Test → Debug → Security → Ship → Learn with autonomous iteration.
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

# /yunc_agent

Run the complete autonomous SDLC cycle.

## Usage

```
/yunc_agent
Goal: <what you want to build or improve>
Iterations: <N per phase, or leave blank for unbounded>
Guard: <optional safety command>
```

## What It Does

1. **Plan** — Read codebase, define goal, create `plan/{date}-{slug}/` with requirements, architecture, tasks, risks.
2. **Develop** — Iterate on tasks from plan. One change per iteration. Commit before verify. Keep or revert.
3. **Test** — Write tests, improve coverage. One test per iteration. Measure with coverage % or test count.
4. **Debug** — If tests fail or bugs found, hunt root cause. One hypothesis per iteration.
5. **Security** — Read-only STRIDE + OWASP + red-team audit. Report only unless `--fix` set.
6. **Ship** — Prepare release, run checklist, dry-run, ship, verify post-ship health.
7. **Learn** — Generate or update docs. Validate against code. Fix stale sections.
8. **Meta-Harness** — After every 10 iterations, evaluate and evolve own prompts/scripts.

## Rules

- Read `SKILL.md` first for the 8 critical rules.
- Read relevant reference protocols before each phase.
- Log every iteration to `yunc-log.tsv`.
- Stop when goal achieved, user interrupts, or iteration limit reached.

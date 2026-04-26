---
name: yunc-agent
description: |
  Autonomous SDLC (Software Development Life Cycle) skill for project-local use.
  Trigger phrases: "run yunc", "full sdlc cycle", "optimize everything", "plan feature", "design architecture", "write code", "implement feature", "build this", "write tests", "increase coverage", "run tests", "hunt bugs", "fix errors", "debug this", "find issue", "security audit", "check vulnerabilities", "stride analysis", "ship release", "deploy this", "prepare pr", "generate docs", "update documentation", "explain codebase".
  This skill runs the full SDLC loop: Plan → Develop → Test → Debug → Security → Ship → Learn, with autonomous iteration and mechanical verification.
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

# Yunc-Agent: Autonomous SDLC Skill

Turn any coding session into a relentless, measurable improvement engine.

## How It Works

```
LOOP (for each phase, or across phases):
  1. Review current state + git history + results log
  2. Pick the next change (based on what worked, what failed, what's untried)
  3. Make ONE focused change
  4. Git commit (before verification)
  5. Run mechanical verification (tests, benchmarks, scores, checklists)
  6. If improved → keep. If worse → git revert. If crashed → fix or skip.
  7. Log the result
  8. Repeat until done or interrupted.
```

## 8 Critical Rules

1. **Loop until done** — unbounded: forever. Bounded: N iterations then summarize.
2. **Read before write** — understand full context before modifying.
3. **One change per iteration** — atomic changes. If it breaks, you know why.
4. **Mechanical verification only** — no subjective "looks good." Use metrics.
5. **Automatic rollback** — failed changes revert instantly.
6. **Simplicity wins** — equal results + less code = KEEP.
7. **Git is memory** — experiments committed with `experiment:` prefix, `git revert` preserves failed experiments in history. Agent MUST read `git log` + `git diff` before each iteration.
8. **When stuck, think harder** — re-read, combine near-misses, try radical changes.

## Quick Decision Guide

| I want to... | Use |
|---|---|
| Run full SDLC cycle | `/yunc_agent` |
| Plan a feature or architecture | `/yunc_plan` |
| Implement code with TDD | `/yunc_develop` |
| Write tests or improve coverage | `/yunc_test` |
| Hunt and fix bugs | `/yunc_debug` |
| Run security audit | `/yunc_security` |
| Ship a release or PR | `/yunc_ship` |
| Generate or update docs | `/yunc_learn` |

## Guard — Prevent Regressions

When optimizing a metric, the loop might break existing behavior. Guard is an optional safety net.

```
/yunc_test
Goal: Increase test coverage from 60% to 85%
Verify: npm test -- --coverage | grep "All files"
Guard: npm run lint
```

- **Verify** = "Did the metric improve?" (the goal)
- **Guard** = "Did anything else break?" (the safety net)

If the metric improves but the guard fails, the agent reworks the optimization (up to 2 attempts). Guard/test files are never modified.

## Results Tracking

Every iteration is logged in TSV format to `yunc-log.tsv`:

```
phase       iteration  commit   metric  delta   status    description
plan        0          a1b2c3d  0.0     0.0     baseline  initial state
develop     1          b2c3d4e  12.5    +12.5   keep      add auth module
test        2          c3d4e5f  78.2    +5.7    keep      add auth unit tests
debug       3          d4e5f6a  0       0       keep      fix null pointer in login
```

## Crash Recovery

| Failure | Response |
|---|---|
| Syntax error | Fix immediately, don't count as iteration |
| Runtime error | Attempt fix (max 3 tries), then move on |
| Resource exhaustion | Revert, try smaller variant |
| Infinite loop / hang | Kill after timeout, revert |
| External dependency | Skip, log, try different approach |

## Meta-Harness Integration

This skill includes a self-improvement layer. After every 10 iterations, the agent reads `references/08-meta-harness.md` and evaluates whether its own prompts, scripts, or checklists should evolve based on what passed or failed in this codebase. The harness improves with use.

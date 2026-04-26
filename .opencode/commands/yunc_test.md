---
name: yunc_test
description: |
  Write tests, improve coverage, and verify quality.
  Trigger phrases: "write tests", "increase coverage", "run tests", "test this", "add tests", "improve test coverage".
  Iteratively adds tests one at a time, measuring coverage or test count as the metric.
tools:
  - bash
  - read
  - edit
  - write
  - glob
context: inline
disable-model-invocation: false
---

# /yunc_test

Autonomous test writing and coverage improvement loop.

## Usage

```
/yunc_test
Goal: <coverage target, e.g., "80% line coverage">
Iterations: <N, or blank for unbounded>
Guard: <optional safety command>
```

## What It Does

1. **Detect Stack** — Runs `scripts/detect-stack.sh` for test runner.
2. **Baseline** — Run tests, record coverage % as iteration 0.
3. **Identify Gaps** — Use coverage report to find untested branches/functions.
4. **Write ONE Test** — Focus on a single untested path.
5. **Commit** — `git commit -m "experiment: test - <what is tested>"`
6. **Verify** — Run test suite + coverage.
7. **Decide** — Coverage increased? Keep. Decreased? Revert unless regression test.
8. **Log** — Append to `yunc-log.tsv`.
9. **Repeat** — Until goal met or iteration limit reached.

## Rules

- One test per iteration.
- Tests must be deterministic (no randomness, no external calls without mocks).
- Test edge cases: null, empty, max length, concurrency, errors.
- Read `references/03-test-protocol.md` for full workflow.

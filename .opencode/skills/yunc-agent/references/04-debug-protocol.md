# Debug Protocol

## When to Use

- Tests are failing
- Runtime errors or exceptions
- Unexpected behavior or performance degradation
- User reports a bug

## Inputs

- Error messages, stack traces, or symptom description
- Scope (files or directories to investigate)
- `yunc-log.tsv` for recent changes that may have caused the issue

## Outputs

- Root cause analysis
- Minimal reproduction steps
- Fix (or handoff to `/yunc_develop` if complex)
- Updated `yunc-log.tsv`

## Workflow

1. **Gather Symptoms** — Collect error messages, logs, and user reports.
2. **Recon** — Map the error surface. Read files mentioned in stack traces. Check `git log` for recent changes.
3. **Hypothesize** — Form a specific, testable hypothesis. "The bug is caused by X because Y."
4. **Test Hypothesis** — Make ONE minimal change to prove or disprove the hypothesis.
5. **Classify** — Confirmed (reproduced), Disproven (ruled out), or Inconclusive (need more data).
6. **Log** — Record hypothesis, evidence, and classification.
7. **Repeat** — Form next hypothesis. Use 7 techniques:
   - Binary search (comment out half the code)
   - Differential debugging (compare working vs broken version)
   - Minimal reproduction (smallest input that triggers bug)
   - Trace execution (add logging at key points)
   - Pattern search (has this bug pattern occurred before?)
   - Working backwards (from error to cause)
   - Rubber duck (explain the code line by line)

## Rules

- One hypothesis per iteration.
- Every finding requires code evidence (file:line + reproduction steps).
- Every disproven hypothesis is logged — equally valuable.
- Do not fix until root cause is confirmed.
- If fix is simple (< 10 lines), apply directly. If complex, create a task for `/yunc_develop`.

## Verification

- Bug no longer reproduces with the reproduction steps.
- Existing tests pass.
- New regression test added (if applicable).

## Integration

- Confirmed bugs are fixed via `/yunc_develop` or directly if trivial.
- Regression tests feed into `/yunc_test`.
- Debug findings update `references/gotchas.md`.

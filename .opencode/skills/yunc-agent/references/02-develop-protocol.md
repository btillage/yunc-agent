# Develop Protocol

## When to Use

- Implementing a task from `plan/tasks.md`
- Writing new code or refactoring existing code
- Adding features with Test-Driven Development (TDD)

## Inputs

- `plan/{latest}/tasks.md` (if exists)
- **Validated spec + constraints + test cases** from CEA
- Current codebase state
- Stack detection results from `scripts/detect-stack.sh`

## Pre-Condition

Development MUST NOT begin until the task has passed CEA validation. Every code change
must respect the documented constraints, failure modes, and environment assumptions.

## Outputs

- Modified source files
- New test files (if TDD)
- Git commit with `experiment:` prefix
- Updated `yunc-log.tsv`

## Workflow

1. **Read Task** — Pick ONE task from tasks.md or user input.
2. **Read Context** — Read all files the task will modify or depend on.
3. **Detect Stack** — Run `scripts/detect-stack.sh` to know language, test runner, and conventions.
4. **Write Tests First (TDD)** — If the task is a feature, write a failing test first. If refactoring, ensure existing tests pass.
5. **Implement Change** — Make ONE focused change. Prefer readable over clever. Follow existing code style.
6. **Commit** — `git add -A && git commit -m "experiment: <phase> - <description>"`
7. **Verify** — Run `scripts/verify.sh` with the detected verify command.
8. **Guard Check** — If Guard defined, run it. If fails, attempt fix (max 2 tries).
9. **Decide** — Improved? Keep. Worse? `git revert HEAD`. Same? Keep if simpler.
10. **Log** — Append result to `yunc-log.tsv`.

## Rules

- ONE change per iteration. If a task needs 5 files, split into 5 iterations.
- Never modify test files to make them pass (except when the test itself is the bug).
- If the change introduces a new dependency, add it to `package.json`, `requirements.txt`, etc. in a separate commit.
- Follow existing naming conventions, import order, and formatting.

## Verification

- Code compiles/builds successfully.
- New tests pass (if TDD).
- Existing tests still pass (Guard).
- No lint/type errors.

## Integration

- Develop output feeds directly into `/yunc_test` for coverage verification.
- If tests fail, hand off to `/yunc_debug`.
- After every 3 develop iterations, suggest running `/yunc_test`.

# Test Protocol

## When to Use

- Writing tests for newly developed features
- Improving test coverage
- Running the full test suite
- Mutation testing to verify test quality

## Inputs

- Source files from develop phase
- `plan/{latest}/tasks.md` for test scope
- Stack detection results

## Outputs

- New or updated test files
- Coverage report
- Updated `yunc-log.tsv`

## Workflow

1. **Detect Stack** — Run `scripts/detect-stack.sh` for test runner and coverage tools.
2. **Establish Baseline** — Run tests once, record coverage % as iteration 0.
3. **Identify Gaps** — Use coverage report to find untested branches, functions, or edge cases.
4. **Write ONE Test** — Focus on a single untested path. Write the minimal test that covers it.
5. **Commit** — `git commit -m "experiment: test - <what is being tested>"`
6. **Verify** — Run test suite + coverage. Metric: coverage % (higher is better) OR test count.
7. **Guard** — Ensure no tests were broken by new test code.
8. **Decide** — Coverage increased? Keep. Decreased or same? Revert unless the test is a needed regression test.
9. **Log** — Append to `yunc-log.tsv`.
10. **Repeat** — Until coverage goal met or iteration limit reached.

## Rules

- One test or test file per iteration.
- Tests must be deterministic — no randomness, no external dependencies unless mocked.
- Name tests descriptively: `test_<function>_<scenario>_<expected>`.
- Use Arrange-Act-Assert structure.
- Mock external services, databases, and APIs.
- Edge cases first: null, empty, max length, concurrency, error paths.

## Verification

- All tests pass.
- Coverage metric improves (or stays same if adding regression tests).
- No test takes > 5 seconds.

## Integration

- Test failures trigger `/yunc_debug`.
- Coverage gaps inform `/yunc_learn` (document untested behavior).
- Stable test suite enables confident `/yunc_ship`.

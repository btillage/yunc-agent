# SDLC Cross-Phase Checklist

This checklist verifies that a phase is truly complete before handing off to the next phase.

## Context Gate (Before ANY Phase)

- [ ] CAA has run and produced a context graph
- [ ] CEA has validated constraints and detected no critical reality gaps
- [ ] Constraints, failure modes, and environment assumptions are documented
- [ ] If any gate fails → REFUSE execution with structured JSON refusal

## Plan → Develop Handoff

- [ ] Requirements are measurable and verifiable
- [ ] Architecture includes a diagram
- [ ] Every task is ≤200 lines of change
- [ ] Risks are identified with mitigations
- [ ] `yunc-log.tsv` has a baseline entry for plan phase
- [ ] Constraints from CEA are incorporated into plan

## Develop → Test Handoff

- [ ] Code compiles/builds without errors
- [ ] New features have corresponding tests (TDD)
- [ ] Existing tests pass (Guard check)
- [ ] No lint or type errors
- [ ] Changes are committed with `experiment:` prefix
- [ ] `yunc-log.tsv` logged the develop iteration

## Test → Debug Handoff

- [ ] All tests pass
- [ ] Coverage metric meets goal (or improved)
- [ ] No flaky tests (run suite 3x to confirm)
- [ ] `yunc-log.tsv` logged the test iteration
- [ ] If tests failed, debug phase is triggered automatically

## Debug → Develop/Test Handoff

- [ ] Root cause is confirmed, not guessed
- [ ] Minimal reproduction exists
- [ ] Fix is applied and verified
- [ ] Regression test added (if applicable)
- [ ] `yunc-log.tsv` logged the debug iteration
- [ ] `references/gotchas.md` updated with new anti-pattern

## Any Phase → Security Handoff

- [ ] Significant feature or refactor completed
- [ ] New entry points or data flows introduced
- [ ] Dependencies updated

## Security → Ship Handoff

- [ ] No Critical findings
- [ ] High findings have remediation plans or accepted risks
- [ ] Dependency CVEs resolved or documented
- [ ] `security/{date}-{slug}/` report generated

## Ship → Learn Handoff

- [ ] Ship succeeded (dry-run or actual)
- [ ] Changelog generated
- [ ] Rollback plan documented and tested
- [ ] `ship/{date}-{slug}/` artifacts created

## Learn → Plan Handoff

- [ ] Docs reflect current code state
- [ ] All internal links resolve
- [ ] Architecture diagram is up to date
- [ ] `docs/` directory committed

## Meta-Harness Trigger

- [ ] 10 iterations completed across any phase(s)
- [ ] Analyze `yunc-log.tsv` for patterns
- [ ] Propose ONE harness improvement
- [ ] Evaluate and log result

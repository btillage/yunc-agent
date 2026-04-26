# Gotchas

## High-Signal Anti-Patterns

This file is a living document. Every time the agent makes a mistake, add the correction here. Over time, this becomes the most valuable reference in the skill.

### General

1. **Always read before writing.** Never modify a file you haven't read in full.
2. **One change per iteration.** If you think you need two changes, do two iterations.
3. **Git commit BEFORE verify.** If verify crashes, you can still revert.
4. **Never skip the Guard.** Even if the metric improved, a failing Guard means something broke.
5. **Simpler is better.** If two solutions produce the same result, keep the one with fewer lines.

### Plan Phase

6. **Requirements must be verifiable.** "Fast" is bad. "API p95 < 100ms" is good.
7. **Don't over-engineer architecture.** Start with the simplest design that meets requirements.
8. **Every task must fit in one iteration.** If a task needs >200 lines, split it.

### Develop Phase

9. **Follow existing conventions.** Match import order, naming style, and indentation of surrounding code.
10. **Don't introduce new dependencies lightly.** Each dependency is a liability.
11. **Write the test first.** If you can't write a test first, you don't understand the requirement.
12. **Never modify tests to make them pass.** Fix the code, not the test.

### Test Phase

13. **Tests must be deterministic.** No randomness, no time-based assertions, no external calls without mocks.
14. **Test the edge cases.** Null, empty, max length, concurrency, errors.
15. **One test per behavior.** Don't test 5 things in one test function.

### Debug Phase

16. **Confirm root cause before fixing.** A fix without understanding is a band-aid.
17. **Log every hypothesis.** Even disproven ones are valuable — they narrow the search space.
18. **Minimal reproduction first.** If you can't reproduce it in 5 lines, you don't understand it.

### Security Phase

19. **Read-only by default.** Never auto-fix unless `--fix` is explicitly set.
20. **Every finding needs code evidence.** File:line + attack scenario. No theoretical fluff.
21. **Check dependencies for CVEs.** `npm audit`, `pip-audit`, etc.

### Ship Phase

22. **Dry-run first.** Always validate before executing.
23. **Have a rollback plan.** If you can't undo it, don't ship it.
24. **Blockers are blockers.** Don't `--force` past a blocker unless you accept the risk.

### Learn Phase

25. **Docs should be concise.** Don't restate what the code already says clearly.
26. **Verify examples.** Every code example must actually run.
27. **Cross-reference.** Link between docs so readers can navigate.

### Meta-Harness

28. **One harness change at a time.** If you change 3 things, you won't know which helped.
29. **Never remove safety rules.** You can refine them, but never delete them.
30. **Log harness changes.** Future you (and future agents) need to know what changed and why.

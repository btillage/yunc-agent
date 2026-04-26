# Meta-Harness Protocol

## Purpose

This skill includes a self-improvement layer inspired by Stanford's Meta-Harness research. After every 10 iterations across any phase, the agent evaluates whether its own prompts, scripts, or checklists should evolve based on what passed or failed in this specific codebase.

## Core Idea

> The harness (scaffolding around the agent: prompts, scripts, verification commands) is not static. It evolves based on empirical results.

## When to Trigger

- After every 10 iterations in any phase
- When a phase consistently fails (> 50% revert rate)
- When the user explicitly requests optimization
- After shipping a release

## Workflow

1. **Read Log** — Analyze `yunc-log.tsv` for the last 10 iterations.
2. **Compute Stats** —
   - Keep rate (kept / total)
   - Average improvement per kept iteration
   - Most common failure reason
   - Phase that took longest
3. **Identify Bottlenecks** —
   - Is the verify command slow? Optimize it.
   - Are tests flaky? Stabilize them.
   - Is the scope too broad? Narrow it.
   - Are prompts causing bad changes? Rewrite them.
4. **Propose Harness Change** — Generate ONE candidate improvement to:
   - `references/XX-*.md` (update protocol wording)
   - `scripts/*.sh` (optimize detection or verification)
   - `SKILL.md` (refine rules or descriptions)
   - `references/gotchas.md` (add new anti-pattern)
5. **Evaluate Change** — Apply the change, run next iteration, compare keep rate.
6. **Decide** — Improved? Keep harness change. Worse? Revert harness change.

## Rules

- ONE harness change per meta-iteration.
- Never remove critical safety rules.
- Prefer additive changes (new Gotchas) over structural changes.
- Log harness changes separately in `meta-harness-log.tsv`.
- User can disable with `--no-meta` flag.

## Example Harness Evolutions

| Observation | Harness Change |
|---|---|
| `npm test` takes 3 min | Switch to `npm test -- --testPathPattern` for scoped tests |
| Coverage always drops after develop | Add pre-commit coverage check to develop protocol |
| Python projects use pytest, not unittest | Update `detect-stack.sh` to prefer pytest |
| Security audit misses env var leaks | Add `grep -r "process.env"` to security recon |

## Verification

- Next iteration completes faster OR with higher keep rate.
- No safety regressions.
- Change is documented in `meta-harness-log.tsv`.

## Integration

- Meta-harness is a background process. It does not block SDLC phases.
- Improvements benefit all future invocations of this skill on this codebase.

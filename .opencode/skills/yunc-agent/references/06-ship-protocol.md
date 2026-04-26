# Ship Protocol

## When to Use

- Preparing a pull request
- Deploying to staging or production
- Releasing a new version
- Shipping content, docs, or marketing assets

## Inputs

- All changes since last ship point
- Test results (from `/yunc_test`)
- Security audit results (from `/yunc_security`)
- `plan/{latest}/tasks.md` for scope verification

## Outputs

- Staged/merged/ deployed artifact
- `ship/{date}-{slug}/` directory containing:
  - `checklist.md` — completed shipping checklist
  - `changelog.md` — what changed, why, and who is affected
  - `rollback-plan.md` — how to revert if something goes wrong
- Updated `yunc-log.tsv`

## Workflow (8 Phases)

1. **Identify** — Auto-detect what is being shipped (code PR, deployment, release, content, design).
2. **Inventory** — List all files changed, dependencies updated, and configurations modified.
3. **Checklist** — Generate domain-specific checklist. Every item mechanically verifiable.
4. **Prepare** — Stage changes, bump version, update changelog, tag release.
5. **Dry-Run** — Run all verification steps without actually shipping.
6. **Ship** — Execute the actual ship action (merge, deploy, publish).
7. **Verify** — Confirm the ship succeeded (health checks, smoke tests, verify live).
8. **Log** — Record ship details. If monitoring requested, observe for N minutes.

## Domain-Specific Checklists

| Type | Key Checks |
|---|---|
| code-pr | Tests pass, lint clean, reviewable diff, linked issue |
| code-release | Version bumped, changelog updated, tag created, artifacts built |
| deployment | Config validated, secrets set, DB migrations ready, rollback tested |
| content | Links work, images load, SEO meta set, accessibility checked |

## Rules

- `--dry-run` validates everything without shipping.
- `--auto` approves if checklist passes.
- `--force` skips non-critical items (blockers still enforced).
- `--rollback` undoes last ship action.
- Blockers must pass. Warnings can be force-skipped.

## Verification

- All checklist blockers pass.
- Smoke tests succeed post-ship.
- Rollback plan is documented and tested.

## Integration

- Requires clean `/yunc_test` and `/yunc_security` state.
- Post-ship monitoring can trigger `/yunc_debug` if errors detected.
- Changelog feeds into `/yunc_learn` documentation.

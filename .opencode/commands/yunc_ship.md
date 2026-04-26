---
name: yunc_ship
description: |
  Ship code, content, or releases through a universal 8-phase workflow.
  Trigger phrases: "ship release", "deploy this", "prepare pr", "merge this", "publish", "release", "go live", "push to production".
  Auto-detects ship type and generates domain-specific checklists. Every item is mechanically verifiable.
tools:
  - bash
  - read
  - edit
  - write
  - glob
context: inline
disable-model-invocation: false
---

# /yunc_ship

Universal shipping workflow for code, content, releases, and deployments.

## Usage

```
/yunc_ship
--auto: <auto-approve if checklist passes>
--dry-run: <validate everything but don't ship>
--force: <skip non-critical items>
--rollback: <undo last ship action>
--monitor <N>: <post-ship monitoring for N minutes>
--type <type>: <override auto-detection>
--checklist-only: <just check readiness>
```

## What It Does (8 Phases)

1. **Identify** — Auto-detect ship type (code-pr, code-release, deployment, content, etc.).
2. **Inventory** — List all changed files, dependencies, configs.
3. **Checklist** — Generate domain-specific, mechanically verifiable checklist.
4. **Prepare** — Stage changes, bump version, update changelog, tag.
5. **Dry-Run** — Run all verification without shipping.
6. **Ship** — Execute actual ship action.
7. **Verify** — Confirm success (health checks, smoke tests).
8. **Log** — Record ship details. Monitor if requested.

## Supported Types

| Type | Description |
|---|---|
| code-pr | Pull request |
| code-release | Version release |
| deployment | Infrastructure deploy |
| content | Blog, docs, media |
| marketing-email | Email campaign |
| marketing-campaign | Ad/marketing push |
| sales | Proposal, deck |
| research | Paper, report |
| design | Assets, mockups |

## Rules

- Dry-run first if uncertain.
- Blockers must pass. Warnings can be `--force` skipped.
- Have a rollback plan before shipping.
- Read `references/06-ship-protocol.md` for full workflow.

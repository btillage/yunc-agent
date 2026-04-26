---
name: yunc_plan
description: |
  Plan a new feature, architecture, or refactor.
  Trigger phrases: "plan feature", "design architecture", "break down tasks", "create roadmap", "plan this out", "how should we build this".
  Converts vague goals into concrete, measurable plans with tasks, architecture, and risks.
tools:
  - bash
  - read
  - write
  - glob
context: inline
disable-model-invocation: false
---

# /yunc_plan

Interactive planning wizard. Converts your goal into a validated, ready-to-execute configuration.

## Usage

```
/yunc_plan
Goal: <what you want to build>
```

## What It Does

1. **Read Context** — Scans codebase for relevant files, conventions, and existing architecture.
2. **Capture Goal** — Extracts or asks for a mechanical metric (how will we know it's done?).
3. **Define Scope** — Determines which files can be modified vs read-only.
4. **Design Architecture** — Sketches components, data flow, interfaces. Includes Mermaid diagram.
5. **Decompose Tasks** — Breaks goal into ordered tasks, each fitting in one develop iteration.
6. **Identify Risks** — Flags unknowns, dependencies, and areas needing spikes.
7. **Confirm and Output** — Shows plan summary, then writes `plan/{date}-{slug}/` directory.

## Output

```
plan/{date}-{slug}/
  requirements.md   # User stories + acceptance criteria
  architecture.md   # Component diagram + data flow
  tasks.md          # Ordered checklist with estimates
  risks.md          # Technical risks + mitigations
```

## Rules

- Every requirement must have a "how to verify" section.
- Every task must be ≤200 lines of change.
- Architecture must include at least one diagram.
- Read `references/01-plan-protocol.md` for full workflow.

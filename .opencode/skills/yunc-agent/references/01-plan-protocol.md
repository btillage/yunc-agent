# Plan Protocol

## When to Use

- Starting a new feature, module, or refactor
- Breaking down vague requirements into concrete tasks
- Defining architecture before writing code
- Creating or updating a project roadmap

## Inputs

- Goal description (user-provided or inferred from context)
- **Context Acquisition output** — validated context graph, signals, constraints
- Existing codebase state (read relevant files first)
- Any existing issues, tickets, or design docs

## Pre-Condition

Planning MUST NOT begin until CAA (Context Acquisition Agent) has produced a context graph
and CEA (Context Enforcement Agent) has validated constraints. If context is missing,
refuse execution and return `status: REFUSED`.

## Outputs

- `plan/{date}-{slug}/` directory containing:
  - `requirements.md` — user stories, acceptance criteria
  - `architecture.md` — component diagram, data flow, interfaces
  - `tasks.md` — ordered checklist with estimates
  - `risks.md` — technical risks and mitigations
- Updated `yunc-log.tsv` with plan phase entries

## Workflow

1. **Gather Context** — Read existing code, docs, and issues related to the goal.
2. **Extract Requirements** — Convert the goal into measurable acceptance criteria. Every criterion must be verifiable.
3. **Design Architecture** — Sketch components, interfaces, and data flow. Prefer simple over clever.
4. **Decompose Tasks** — Break into tasks that can each fit in ONE develop iteration (≤200 lines of change).
5. **Identify Risks** — Flag unknowns, external dependencies, and areas needing spikes.
6. **Validate Plan** — Review with user if interactive; otherwise proceed.
7. **Log Baseline** — Record plan state as iteration 0 in `yunc-log.tsv`.

## Verification

- Every requirement has a "how to verify" section.
- Every task references files it will create or modify.
- Architecture includes at least one diagram (ASCII or Mermaid).

## Integration

- Plan output is consumed by `/yunc_develop` (tasks.md becomes iteration targets).
- Architecture.md is referenced by `/yunc_security` for threat modeling.
- Risks.md feeds into `/yunc_test` edge-case generation.

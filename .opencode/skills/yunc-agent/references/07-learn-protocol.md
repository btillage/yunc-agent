# Learn Protocol

## When to Use

- Onboarding to a new codebase
- After significant changes, updating stale docs
- Generating API reference from code
- Creating architecture diagrams
- Checking documentation health

## Inputs

- Entire codebase (or diff since last update)
- Existing docs (if any)
- `plan/{latest}/architecture.md` (if exists)

## Outputs

- `docs/` directory containing:
  - `README.md` — project overview
  - `ARCHITECTURE.md` — component diagrams and data flow
  - `API.md` — auto-generated API reference
  - `TESTING.md` — how to run tests, coverage expectations
  - `CONTRIBUTING.md` — setup, conventions, PR process
- Updated `yunc-log.tsv`

## Modes

| Mode | Description |
|---|---|
| init | Create docs from scratch |
| update | Refresh existing docs after code changes |
| check | Read-only health report (stale docs, missing coverage) |
| summarize | Quick 1-page overview |

## Workflow

1. **Scout Codebase** — Map structure, identify key modules, entry points, and conventions.
2. **Detect Project Type** — Framework, language, build tool. Informs doc templates.
3. **Generate Docs** — Create or update markdown files. Include Mermaid diagrams for architecture.
4. **Validate Docs** — Cross-reference docs against code. Flag stale or missing sections.
5. **Fix Loop** — If validation finds issues, fix docs (max 3 retries).
6. **Log** — Record what was generated or updated.

## Rules

- Docs should be concise. Avoid restating the obvious.
- Include code examples for every public API.
- Architecture diagrams use Mermaid syntax.
- Link between docs (cross-references).
- `--file <path>` for selective single-doc update.
- `--format <type>` for alternative output (e.g., `html`, `pdf`).

## Verification

- All code examples compile/run.
- All internal links resolve.
- Architecture diagram matches current code structure.
- No stale references to deleted files or renamed functions.

## Integration

- Generated docs are shipped with `/yunc_ship`.
- Doc gaps inform `/yunc_plan` (add documentation tasks).
- Architecture docs feed `/yunc_security` threat modeling.

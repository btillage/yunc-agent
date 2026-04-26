---
name: yunc_learn
description: |
  Generate, update, or validate documentation.
  Trigger phrases: "generate docs", "update documentation", "explain codebase", "document this", "write readme", "create architecture doc", "check docs".
  Scouts codebase, generates docs, validates against code, fixes stale sections. 4 modes: init, update, check, summarize.
tools:
  - bash
  - read
  - write
  - glob
  - grep
context: inline
disable-model-invocation: false
---

# /yunc_learn

Autonomous documentation engine.

## Usage

```
/yunc_learn
--mode <mode>: init | update | check | summarize
--depth <level>: shallow | standard | deep
--file <path>: update only one doc
--format <type>: markdown (default) | html
```

## Modes

| Mode | Description |
|---|---|
| init | Create docs from scratch |
| update | Refresh existing docs after code changes |
| check | Read-only health report |
| summarize | Quick 1-page overview |

## What It Does

1. **Scout Codebase** — Map structure, key modules, entry points.
2. **Detect Project Type** — Framework, language, build tool.
3. **Generate Docs** — Create/update markdown with Mermaid diagrams.
4. **Validate** — Cross-reference docs against code. Flag stale sections.
5. **Fix Loop** — Fix docs if validation finds issues (max 3 retries).
6. **Log** — Record what was generated.

## Output

```
docs/
  README.md        # Project overview
  ARCHITECTURE.md  # Component diagrams + data flow
  API.md           # Auto-generated API reference
  TESTING.md       # How to run tests
  CONTRIBUTING.md  # Setup + conventions + PR process
```

## Rules

- Docs should be concise. Avoid restating the obvious.
- Include code examples for every public API.
- Architecture diagrams use Mermaid syntax.
- Cross-reference between docs.
- Read `references/07-learn-protocol.md` for full workflow.

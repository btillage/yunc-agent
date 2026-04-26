# AGENTS.md

## Project: yunc-agent

**Purpose:** Project-local OpenCode skill for autonomous SDLC (Software Development Life Cycle) execution.

## Architecture

This is not an application. It is an **Agent Skill** that lives inside `.opencode/skills/yunc-agent/` and is invoked via 8 command files in `.opencode/commands/`.

### Design Principles

1. **Progressive Disclosure** — `SKILL.md` is lean. Detailed protocols live in `references/` and are loaded on demand.
2. **Trigger-Optimized** — Every command description includes explicit trigger phrases so OpenCode actually invokes them.
3. **Mechanical Verification** — No subjective "looks good." Every phase has a metric.
4. **Git as Memory** — Every iteration is committed. Failures are reverted. History is preserved.
5. **Self-Improving** — `references/08-meta-harness.md` enables the agent to evolve its own prompts/scripts based on empirical results.

## File Conventions

- **Reference protocols** (`references/01-*.md` through `08-*.md`) — Phase-specific workflows. Numbered for ordering.
- **Gotchas** (`references/gotchas.md`) — Living anti-pattern document. Add to it every time the agent makes a mistake.
- **Checklist** (`references/sdlc-checklist.md`) — Cross-phase handoff verification.
- **Scripts** (`scripts/*.sh`) — Shell utilities for stack detection, verification, and logging.
- **Commands** (`.opencode/commands/*.md`) — User-facing command definitions with YAML frontmatter.

## Frontmatter Standard

Every command file starts with YAML frontmatter:

```yaml
---
name: <command_name>
description: |
  <description with trigger phrases>
tools:
  - bash
  - read
  - edit
  - write
  - glob
  - grep
context: inline | fork
disable-model-invocation: false
---
```

- `context: inline` — Runs in main conversation. Good for quick tasks.
- `context: fork` — Runs in isolated subagent. Good for heavy/debug tasks.
- `disable-model-invocation: false` — Both user and model can invoke.

## Build / Test

There is no build step. The skill is interpreted by OpenCode.

To test:
1. Copy `.opencode/` into a project.
2. Restart OpenCode.
3. Invoke a command: `/yunc_plan Goal: Test feature`

## Contributing

When modifying this skill:

1. Update `SKILL.md` if core rules change.
2. Update the relevant `references/XX-*.md` if phase workflows change.
3. Add new anti-patterns to `references/gotchas.md`.
4. Update command descriptions if trigger phrases need refinement.
5. Test commands in a real project before committing.
6. Update this `AGENTS.md` if conventions change.

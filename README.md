# yunc-agent

**Autonomous SDLC (Software Development Life Cycle) skill for OpenCode.**

Turn any coding session into a relentless, measurable improvement engine. Plan → Develop → Test → Debug → Security → Ship → Learn, with autonomous iteration and mechanical verification.

## What This Is

`yunc-agent` fuses three proven patterns into a single, project-local OpenCode skill:

| Pattern | Source | How We Use It |
|---|---|---|
| **Autonomous Iteration Loop** | [uditgoenka/autoresearch](https://github.com/uditgoenka/autoresearch) | Modify → Verify → Keep/Revert across all SDLC phases |
| **Harness Self-Evolution** | [stanford-iris-lab/meta-harness](https://github.com/stanford-iris-lab/meta-harness) | Agent auto-tunes its own prompts/scripts based on pass/fail history |
| **Folder-Based Skills Architecture** | [Master Claude Code Skills](https://craftbettersoftware.com/p/master-claude-code-skills-in-5-minutes) | Progressive disclosure, trigger-optimized descriptions, living Gotchas |

## Installation

This skill is project-local. Copy the `.opencode/` directory into your project root:

```bash
cp -r /path/to/yunc-agent/.opencode ./.opencode
```

Then restart OpenCode. The commands will be available immediately.

## Commands

| Command | Trigger Phrases | Context |
|---|---|---|
| `/yunc_agent` | "run yunc", "full sdlc cycle", "optimize everything" | Forked subagent |
| `/yunc_plan` | "plan feature", "design architecture", "break down tasks" | Inline |
| `/yunc_develop` | "write code", "implement feature", "build this" | Inline |
| `/yunc_test` | "write tests", "increase coverage", "run tests" | Inline |
| `/yunc_debug` | "hunt bugs", "fix errors", "debug this", "find issue" | Forked subagent |
| `/yunc_security` | "security audit", "check vulnerabilities", "stride analysis" | Forked subagent |
| `/yunc_ship` | "ship release", "deploy this", "prepare pr" | Inline |
| `/yunc_learn` | "generate docs", "update documentation", "explain codebase" | Inline |

## Quick Start

### Plan a Feature

```
/yunc_plan
Goal: Add OAuth2 authentication to the API
```

### Implement with TDD

```
/yunc_develop
Task: Implement JWT token validation middleware
Iterations: 10
Guard: npm test
```

### Improve Test Coverage

```
/yunc_test
Goal: Increase coverage from 60% to 85%
Guard: npm run lint
```

### Hunt a Bug

```
/yunc_debug
Symptom: API returns 500 on POST /users
Scope: src/api/**/*.ts
Iterations: 15
--fix
```

### Security Audit

```
/yunc_security
Iterations: 10
--fix
```

### Ship a Release

```
/yunc_ship
--auto
--monitor 5
```

### Generate Documentation

```
/yunc_learn
--mode init
--depth deep
```

## How It Works

```
LOOP (for each phase, or across phases):
  1. Review current state + git history + results log
  2. Pick the next change (based on what worked, what failed, what's untried)
  3. Make ONE focused change
  4. Git commit (before verification)
  5. Run mechanical verification (tests, benchmarks, scores, checklists)
  6. If improved → keep. If worse → git revert. If crashed → fix or skip.
  7. Log the result to yunc-log.tsv
  8. Repeat until done or interrupted.
```

## 8 Critical Rules

1. **Loop until done** — unbounded or bounded with `Iterations: N`.
2. **Read before write** — understand full context before modifying.
3. **One change per iteration** — atomic changes.
4. **Mechanical verification only** — metrics, not opinions.
5. **Automatic rollback** — failed changes revert instantly.
6. **Simplicity wins** — equal results + less code = KEEP.
7. **Git is memory** — experiments committed with `experiment:` prefix.
8. **When stuck, think harder** — re-read, combine near-misses, radical changes.

## Meta-Harness Self-Improvement

After every 10 iterations, the agent reads `references/08-meta-harness.md` and evaluates whether its own prompts, scripts, or checklists should evolve. The harness improves with use.

## Stack Auto-Detection

The skill automatically detects your project type and test runner:

- **JavaScript/TypeScript**: Jest, Vitest, Playwright
- **Python**: pytest, unittest
- **Rust**: cargo
- **Go**: go test
- **Ruby**: RSpec
- **Java**: Maven, Gradle

## Project Structure

```
.opencode/
├── skills/yunc-agent/
│   ├── SKILL.md                          # Entry point + rules
│   ├── references/
│   │   ├── 01-plan-protocol.md           # Requirements → architecture → tasks
│   │   ├── 02-develop-protocol.md        # TDD/BDD code generation
│   │   ├── 03-test-protocol.md           # Coverage & mutation testing
│   │   ├── 04-debug-protocol.md          # Scientific method bug hunting
│   │   ├── 05-security-protocol.md       # STRIDE + OWASP + red-team
│   │   ├── 06-ship-protocol.md           # Release checklist & dry-run
│   │   ├── 07-learn-protocol.md          # Docs generation & stale-check
│   │   ├── 08-meta-harness.md            # Self-improvement layer
│   │   ├── gotchas.md                    # Living anti-patterns
│   │   └── sdlc-checklist.md             # Cross-phase verification
│   └── scripts/
│       ├── detect-stack.sh               # Auto-detect language & test runner
│       ├── verify.sh                     # Generic verify wrapper
│       └── log-result.sh                 # TSV append helper
└── commands/
    ├── yunc_agent.md                     # /yunc_agent
    ├── yunc_plan.md                      # /yunc_plan
    ├── yunc_develop.md                   # /yunc_develop
    ├── yunc_test.md                      # /yunc_test
    ├── yunc_debug.md                     # /yunc_debug
    ├── yunc_security.md                  # /yunc_security
    ├── yunc_ship.md                      # /yunc_ship
    └── yunc_learn.md                     # /yunc_learn
```

## License

MIT

## Credits

- **[uditgoenka/autoresearch](https://github.com/uditgoenka/autoresearch)** — Autonomous iteration loop
- **[stanford-iris-lab/meta-harness](https://github.com/stanford-iris-lab/meta-harness)** — Harness self-evolution
- **[Daniel Moka / Craft Better Software](https://craftbettersoftware.com/p/master-claude-code-skills-in-5-minutes)** — Skills architecture best practices

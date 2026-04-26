---
name: yunc_context_build
description: |
  Build real-world context for a repository or idea using the Context Acquisition Agent (CAA).
  Trigger phrases: "build context", "research this", "gather context", "context acquisition", "analyze domain".
  Outputs a structured context graph with signals, constraints, patterns, and failure modes.
tools:
  - bash
  - read
  - write
context: inline
disable-model-invocation: false
---

# /yunc_context_build

Run the Context Acquisition Agent to research and synthesize real-world context.

## Usage

```
/yunc_context_build
Input: <repository path or idea description>
```

## What It Does

1. **Analyze Input** — Determines if input is a codebase path or an idea description.
2. **Plan Queries** — Generates multi-axis queries (technical, behavioral, operational, failure-based).
3. **Research Loop** — Iteratively searches, scrapes, extracts, and refines until convergence.
4. **Extract Signals** — Classifies findings into constraints, patterns, failure modes, heuristics.
5. **Score Credibility** — Weights signals by source type, frequency, and recency.
6. **Build Context Graph** — Outputs nodes and edges representing the knowledge graph.

## Output

Structured JSON conforming to `schemas/context_graph.json`.

## Rules

- If research does not converge, report low-confidence warnings.
- All outputs must be machine-readable JSON.
- Never rely on implicit assumptions; document all uncertainties.

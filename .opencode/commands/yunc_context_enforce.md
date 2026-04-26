---
name: yunc_context_enforce
description: |
  Enforce constraints and validate a spec using the Context Enforcement Agent (CEA).
  Trigger phrases: "enforce constraints", "validate spec", "reality check", "constraint enforcement", "check spec".
  Converts context into actionable constraints, detects reality gaps, generates adversarial cases.
tools:
  - bash
  - read
  - write
context: inline
disable-model-invocation: false
---

# /yunc_context_enforce

Run the Context Enforcement Agent to validate a spec against real-world constraints.

## Usage

```
/yunc_context_enforce
Spec: <path to spec.json or inline spec>
```

## What It Does

1. **Load Context** — Reads signals from a prior `yunc_context_build` output.
2. **Convert to Constraints** — Transforms soft insights into hard, testable rules.
3. **Detect Reality Gaps** — Identifies missing assumptions, non-testable claims, impossible flows, contradictions.
4. **Generate Adversarial Cases** — Produces edge cases, failure scenarios, and misuse patterns.
5. **Rewrite Spec** — Outputs augmented spec with constraints, test cases, and refusal conditions.

## Output

Structured JSON conforming to `schemas/validated_spec.json`.

## Rules

- If critical gaps are found, the system must refuse to proceed.
- Every blocker constraint must be testable or flagged.
- Document refusal conditions explicitly.

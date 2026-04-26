---
name: yunc_security
description: |
  Run a security audit using STRIDE, OWASP Top 10, and red-team analysis.
  Trigger phrases: "security audit", "check vulnerabilities", "stride analysis", "owasp check", "red team", "security review", "audit security".
  Read-only by default. Use --fix to enable auto-remediation of Critical/High findings.
tools:
  - bash
  - read
  - glob
  - grep
context: fork
disable-model-invocation: false
---

# /yunc_security

Comprehensive security audit with structured reporting.

## Usage

```
/yunc_security
Iterations: <N for autonomous testing loop>
--diff: <only audit files changed since last audit>
--fix: <auto-fix confirmed Critical/High findings>
--fail-on <severity>: <exit non-zero for CI/CD gating>
```

## What It Does

1. **Codebase Recon** — Map entry points, data flows, trust boundaries, assets.
2. **STRIDE Threat Model** — Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation.
3. **OWASP Top 10 Sweep** — Injection, broken auth, sensitive data exposure, XXE, access control, misconfiguration, XSS, deserialization, known vulns, logging.
4. **Red-Team Analysis** — 4 personas: Script Kiddie, Malicious Insider, Organized Criminal, Nation State.
5. **Autonomous Testing Loop** — Attempt reproduction of Critical/High findings.
6. **Report** — `security/{date}-{slug}/` with structured findings.

## Output

```
security/{date}-{slug}/
  stride-report.md
  owasp-report.md
  redteam-report.md
  findings.tsv
```

## Rules

- Default is read-only. Never auto-fix without `--fix`.
- Every finding requires code evidence (file:line + attack scenario).
- Check dependencies for known CVEs.
- Read `references/05-security-protocol.md` for full workflow.

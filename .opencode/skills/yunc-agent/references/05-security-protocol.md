# Security Protocol

## When to Use

- Before shipping to production
- After significant feature additions
- Periodic audit (monthly or per release)
- When handling sensitive data (PII, auth, payments)

## Inputs

- Full codebase (or diff since last audit)
- Architecture docs (`plan/{latest}/architecture.md`)
- Dependency manifests (`package.json`, `requirements.txt`, etc.)

## Outputs

- `security/{date}-{slug}/` directory containing:
  - `stride-report.md` — threats by STRIDE category
  - `owasp-report.md` — OWASP Top 10 sweep
  - `redteam-report.md` — adversarial analysis with 4 hostile personas
  - `findings.tsv` — structured list of findings with severity
- Updated `yunc-log.tsv`

## Workflow

1. **Codebase Recon** — Map entry points, data flows, trust boundaries, and assets.
2. **Asset Inventory** — List what an attacker would want (data, compute, access).
3. **Trust Boundaries** — Identify where untrusted input crosses a boundary.
4. **STRIDE Threat Model** — For each component, check:
   - Spoofing (authentication)
   - Tampering (integrity)
   - Repudiation (logging)
   - Information Disclosure (confidentiality)
   - Denial of Service (availability)
   - Elevation of Privilege (authorization)
5. **OWASP Top 10 Sweep** — Check for injection, broken auth, sensitive data exposure, XXE, broken access control, security misconfiguration, XSS, insecure deserialization, known vulnerabilities, insufficient logging.
6. **Red-Team Analysis** — Simulate 4 hostile personas:
   - Script Kiddie (automated tools, common exploits)
   - Malicious Insider (authenticated user with limited access)
   - Organized Criminal (targeted attack, financial motive)
   - Nation State (advanced persistent threat, long-term access)
7. **Autonomous Testing Loop** — For each critical/high finding, attempt reproduction. Iterate up to N times.
8. **Report** — Every finding requires code evidence (file:line + attack scenario).

## Rules

- Default is read-only. Use `--fix` flag to enable auto-remediation of confirmed Critical/High findings.
- Never exploit vulnerabilities against live production systems.
- Check dependencies for known CVEs.
- Review secrets management (env vars, key storage, hardcoded tokens).

## Verification

- Every finding has severity (Critical/High/Medium/Low) and code evidence.
- Reproducible attack scenario described.
- `--fail-on <severity>` can gate CI/CD.

## Integration

- Critical findings block `/yunc_ship`.
- Fixes applied via `/yunc_develop` or `/yunc_fix`.
- Security patterns update `references/gotchas.md`.

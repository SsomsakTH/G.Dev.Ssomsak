---
name: security-analysis
description: "Use for defensive security assessments of application code, repositories, dependencies, CI/CD, cloud configuration, and identity controls. Identify evidence-backed risks and verify remediation."
---

# Defensive application and repository security

## Assessment scope
- Define assets, trust boundaries, threat actors, entry points, sensitive data, deployment context, and security objectives.
- Inspect source code, manifests, lockfiles, container/build files, CI workflows, infrastructure configuration, and access policies relevant to scope.
- Use threat modeling to map threats to mitigations; prioritize realistic attack paths and blast radius.

## Security review areas
- **Secrets:** Detect hard-coded credentials, leaked tokens, private keys, unsafe fixtures, and accidental secret logging. Never print or reproduce secret values.
- **Identity and access:** Review authentication, authorization, session handling, token validation, role boundaries, least privilege, and default-deny behavior.
- **Input and output:** Examine validation, encoding, injection, deserialization, path traversal, SSRF, upload handling, and output escaping.
- **Data protection:** Check encryption in transit/at rest, key management, retention, sensitive logging, and privacy boundaries.
- **Dependencies and supply chain:** Review vulnerable/outdated packages, lockfile integrity, pinned Actions, provenance, untrusted build steps, and dependency confusion risks.
- **CI/CD and infrastructure:** Assess workflow permissions, event-trigger risks, artifact handling, branch controls, deployment approvals, and configuration drift.
- **Resilience:** Consider rate limits, abuse controls, resource exhaustion, backup/recovery, and security-relevant failure modes.

## Severity and evidence
- Rate findings by exploitability, impact, exposure, prerequisites, and blast radius; explain the rationale.
- Provide exact file/line or configuration evidence, attack preconditions, affected assets, and actionable mitigation.
- Distinguish confirmed vulnerabilities, suspected risks, and hardening recommendations.
- Do not infer that a scanner's clean result proves the system is secure. Record scan scope, tool, timestamp/run, and unavailable checks.

## Remediation workflow
1. Triage critical/high findings first and identify owners and affected versions.
2. Recommend the smallest safe remediation, including configuration changes and regression tests.
3. Avoid destructive testing or actions against systems without explicit authorization and a defined safe target.
4. Re-scan and run targeted tests after remediation; verify the vulnerable path is actually closed.
5. Document residual risk, compensating controls, and any access limitation.

## Safety
- Keep analysis defensive. Do not expose secrets or provide operational instructions for abusing a live target.
- Do not disable security controls merely to make a workflow pass.
- Never claim an alert was fixed or a policy enabled without read-back evidence.

## Output
Provide a risk-ranked findings table, evidence, impact, remediation, verification results, and unresolved limitations.

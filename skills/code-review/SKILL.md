---
name: code-review
description: "Use when reviewing patches, commits, or pull requests for correctness, regressions, security, maintainability, and test adequacy. Prioritize reproducible findings with precise file and line evidence."
---

# Evidence-based code review

## Review preparation
- Establish the change's purpose, acceptance criteria, affected components, supported platforms, and compatibility constraints.
- Read the full diff and inspect surrounding code, callers, configuration, tests, and relevant history.
- Identify trust boundaries, data flows, state transitions, error paths, and external dependencies touched by the patch.
- Treat comments and PR claims as hypotheses; verify them against implementation and tests.

## Review dimensions
1. **Correctness:** Validate control flow, invariants, edge cases, null/empty inputs, ordering, concurrency, and error handling.
2. **Regression risk:** Trace callers and downstream consumers; check API/schema compatibility, migrations, and behavior changes.
3. **Security:** Examine authentication, authorization, input validation, injection surfaces, secrets, logging, cryptography, and dependency exposure.
4. **Reliability:** Check retries, timeouts, idempotency, resource cleanup, race conditions, and failure recovery.
5. **Maintainability:** Assess cohesion, naming, complexity, duplication, documentation, and consistency with project conventions.
6. **Testing:** Verify meaningful positive, negative, boundary, and regression tests; identify untested critical paths.

## Findings standard
- Lead with defects and risks, not stylistic preferences.
- Each finding must include severity (critical/high/medium/low), exact file and line range, triggering condition, concrete impact, and a practical remediation.
- Do not report speculative issues as confirmed defects. State assumptions and missing evidence.
- Avoid duplicate findings and distinguish root causes from symptoms.
- If no actionable findings are found, state the scope reviewed and validation limitations; do not equate a clean review with proof of absence of defects.

## Review workflow
1. Map each requirement to changed code and tests.
2. Inspect the complete patch, including deleted and renamed content.
3. Run or inspect relevant tests, static analysis, type checks, and security scans.
4. Reproduce suspected defects when feasible.
5. Re-check the patch after fixes and ensure each finding is resolved without introducing regressions.
6. Submit a review decision only when the evidence supports it; otherwise provide comments or request changes.

## Output
Provide a prioritized findings list with file/line evidence, impact, remediation, test evidence, residual risks, and an explicit review conclusion.

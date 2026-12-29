---
name: developer-tools
description: "Use when building, configuring, testing, packaging, or troubleshooting developer environments, CLI tools, SDKs, automation scripts, and CI/CD workflows."
---

# Developer tooling and automation

## Environment discovery
- Identify operating system, shell, runtime/compiler versions, package manager, project layout, and supported development targets.
- Inspect manifests, lockfiles, tool configuration, environment templates, and existing scripts before changing setup.
- Prefer reproducible, project-local tooling and documented version constraints over machine-specific assumptions.

## CLI and SDK engineering
- Define command purpose, inputs, outputs, exit codes, error behavior, and compatibility expectations.
- Validate arguments and configuration early; provide actionable error messages and safe defaults.
- Keep commands deterministic where possible; make destructive operations explicit and require confirmation or dry-run support.
- Handle pagination, rate limits, retries, timeouts, partial failures, and idempotency when interacting with remote services.
- Keep credentials outside source control; use environment variables or approved secret stores and provide safe example templates.

## Build, test, and release
1. Establish a clean baseline and reproduce the reported issue.
2. Make the smallest change consistent with project conventions.
3. Add unit/integration tests for normal, invalid, boundary, and failure cases.
4. Run formatters, linters, type checks, tests, and build/package validation.
5. Verify installation and execution from a clean environment when practical.
6. Document supported versions, setup steps, configuration, and migration impacts.

## CI/CD practices
- Pin third-party actions and tools to trusted versions or immutable references according to project policy.
- Grant workflows only the permissions they need; avoid exposing secrets to untrusted pull-request code.
- Cache only safe, reproducible artifacts and validate cache keys.
- Separate build, test, release, and deployment concerns; protect production deployment paths.
- Preserve logs useful for diagnosis while redacting secrets and personal data.

## Troubleshooting
- Gather exact command, exit code, relevant logs, versions, and reproduction steps.
- Isolate whether the failure is environmental, dependency-related, configuration-related, or a code defect.
- Change one causal factor at a time and rerun the smallest relevant test before broader validation.

## Output
Provide prerequisites, exact commands, changed files, compatibility notes, test results, failure diagnosis, and operational caveats.

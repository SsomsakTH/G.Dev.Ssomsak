---
name: google-cloud-firebase
description: "Use when designing, implementing, or troubleshooting Google Cloud and Firebase services, including IAM, Authentication, Firestore, Realtime Database, Cloud Run, emulators, and Android integrations."
---

# Google Cloud and Firebase development

## Project and architecture discovery
- Identify the Google Cloud project, Firebase project linkage, environments, regions, enabled services, billing constraints, and deployment target.
- Map client applications, backend services, identity providers, data stores, and service-to-service trust boundaries.
- Verify current platform behavior and SDK/API versions against official Google documentation before recommending changes.

## Identity and access management
- Apply least-privilege IAM roles at the narrowest practical scope; prefer service identities over user-managed keys.
- Review service-account usage, workload identity, OAuth consent/scopes, token audiences, and credential rotation.
- Do not create, expose, or commit service-account keys or OAuth secrets. Use approved secret management and identity federation patterns.

## Firebase Authentication
- Trace sign-in provider configuration, redirect/deep-link handling, authorized domains, platform bundle identifiers, and token lifecycle.
- Validate ID tokens on trusted backends; never trust client-supplied user IDs or role claims without verification.
- Consider account linking, revoked sessions, MFA, provider-specific limitations, and platform-specific behavior.

## Firestore and Realtime Database
- Treat security rules as authorization logic, not input validation alone.
- Default to deny; test ownership, roles, cross-user access, query constraints, and unauthenticated access.
- Validate schema, data size, indexes, query patterns, transactions, offline behavior, and cost implications.
- Use Firebase Emulator Suite for repeatable rules and integration tests before deployment.

## Cloud Run and backend services
- Review ingress, authentication, service identity, environment variables, secrets, concurrency, scaling, health checks, timeouts, and region.
- Keep public access intentional; authenticate service-to-service calls and validate token audience.
- Check build provenance, container base images, runtime support, logs, and rollback strategy.

## Delivery workflow
1. Inspect project configuration and reproduce the issue in a non-production environment.
2. Propose the smallest architecture or rules change with explicit security and cost implications.
3. Add emulator/unit/integration tests for access-control and failure paths.
4. Validate with local emulators and non-production deployments where authorized.
5. Verify deployed configuration and runtime behavior; never infer deployment success from a successful build alone.

## Output
Include project/service scope, architecture assumptions, relevant IAM and rules considerations, exact validation evidence, cost/security trade-offs, and deployment limitations.

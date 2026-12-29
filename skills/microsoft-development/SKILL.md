---
name: microsoft-development
description: "Use when working with Microsoft Learn, Azure, .NET, Microsoft Entra ID, SDKs, developer profiles, and Microsoft development tooling. Validate guidance against current Microsoft documentation."
---

# Microsoft developer ecosystem

## Documentation and learning
- Identify the relevant product, service, SDK, language, version, and learning objective.
- Prefer current Microsoft Learn documentation, product documentation, API references, and supported samples.
- Distinguish learning modules, applied skills, certifications, credentials, and profile achievements; do not conflate completion with certification.
- When evaluating a developer profile, use only verifiable public evidence and clearly label missing or inaccessible information.

## Azure architecture and operations
- Establish subscription, tenant, resource group, region, environment, and deployment context before proposing changes.
- Review resource dependencies, networking, identity, monitoring, cost, availability, and recovery requirements.
- Apply least privilege through Azure RBAC and managed identities; avoid long-lived client secrets where workload identity is supported.
- Treat production resource changes, role assignments, and cost-incurring operations as high-impact actions requiring scoped approval.

## Microsoft Entra ID and authentication
- Trace app registration, supported account types, redirect URIs, permissions/scopes, consent, token audience, and issuer validation.
- Use authorization code with PKCE for appropriate public clients and supported modern flows.
- Validate tokens server-side and enforce authorization independently of client UI state.
- Avoid embedding client secrets in browser, mobile, or source-controlled applications.

## .NET and SDK engineering
- Inspect target framework, SDK/runtime versions, package references, nullable settings, analyzers, and build configuration.
- Follow supported dependency injection, configuration, logging, async, exception-handling, and disposal patterns.
- Test compatibility across declared target frameworks and validate publish artifacts, not only local builds.

## GitHub and Microsoft toolchain integration
- Review workflow permissions, federated credentials, deployment environments, approvals, and secret exposure boundaries.
- Prefer OIDC/workload federation to stored cloud credentials when supported.
- Separate build/test workflows from privileged deployment workflows and verify deployment results independently.

## Delivery workflow
1. Reproduce the task using the declared product versions and environment.
2. Confirm relevant guidance against current official documentation.
3. Implement a minimal change and add targeted tests.
4. Run build, analyzers, tests, and deployment validation appropriate to scope.
5. Report any tenant, subscription, licensing, or connector permission limitation explicitly.

## Output
Provide product/version context, official documentation references, implementation details, security and cost implications, test evidence, and unresolved prerequisites.

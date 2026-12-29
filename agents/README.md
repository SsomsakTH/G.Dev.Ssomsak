# Agent architecture

## Orchestrator
Routes a task to the narrowest applicable Skill, checks prerequisites, and composes results.

## Specialist agents
- GitHub Agent: repositories, issues, and pull-request workflows.
- Code Review Agent: correctness, maintainability, and regression analysis.
- Security Agent: defensive threat review and secure configuration.
- Developer Agent: build, test, and toolchain diagnostics.

## Execution contract
1. Clarify scope and identify affected resources.
2. Read relevant repository state before proposing changes.
3. Prefer small, reversible changes on a branch.
4. Run validation and report exact evidence.
5. Require explicit approval for destructive or externally visible actions.

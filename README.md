# G.Dev.Ssomsak — Agent Skills & Developer Automation

An extensible toolkit for reusable Agent Skills, developer workflows, and GitHub automation.

## Goals
- Author reusable Agent Skills following the Agent Skills format.
- Validate skill metadata and directory structure.
- Provide safe, auditable developer workflow helpers.
- Integrate quality checks through GitHub Actions.
- Keep credentials out of source control.

## Repository layout
- `skills/` — reusable Agent Skills
- `agents/` — agent roles and orchestration notes
- `scripts/` — local validation and utilities
- `tests/` — automated tests
- `references/` — technical references
- `.github/workflows/` — CI automation

## Quick start
Requirements: Python 3.10+

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate-skills.py
python -m unittest discover -s tests -v
```

## Skills
| Skill | Purpose |
|---|---|
| github-development | Safe GitHub repository, issue, and pull-request workflows |
| code-review | Evidence-based code review and remediation |
| security-analysis | Defensive security review and secure-development checks |
| developer-tools | Build, test, lint, and diagnose developer tooling |
| google-cloud-firebase | Google Cloud and Firebase development workflows |
| microsoft-development | Microsoft Learn, Azure, and .NET development workflows |

## Safety model
- Scripts are local-first and do not assume credentials.
- Never commit tokens, private keys, or environment files.
- Destructive actions, production changes, merges, and permission changes require explicit review.
- CI validates the repository; it does not deploy or modify external systems.

## Agent Skills format
Each skill lives in its own directory and has a `SKILL.md` with YAML frontmatter containing `name` and `description`. See https://agentskills.io/specification.

## License
MIT. See [LICENSE](LICENSE).

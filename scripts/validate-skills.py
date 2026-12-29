#!/usr/bin/env python3
"""Validate Agent Skills directory structure and SKILL.md frontmatter."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(content: str, skill_file: Path) -> tuple[dict, list[str]]:
    """Parse YAML frontmatter and return metadata plus validation errors."""
    errors: list[str] = []
    if not content.startswith("---\n"):
        return {}, [f"{skill_file}: missing YAML frontmatter"]
    closing = content.find("\n---", 4)
    if closing == -1:
        return {}, [f"{skill_file}: unterminated YAML frontmatter"]

    raw = content[4:closing]
    try:
        import yaml
    except ImportError:
        errors.append(f"{skill_file}: PyYAML is required; install requirements-dev.txt")
        return {}, errors

    try:
        metadata = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        return {}, [f"{skill_file}: invalid YAML frontmatter: {exc}"]

    if not isinstance(metadata, dict):
        return {}, [f"{skill_file}: frontmatter must be a YAML mapping"]
    return metadata, errors


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    skill_file = path / "SKILL.md"
    if not skill_file.is_file():
        return [f"{path}: missing SKILL.md"]

    try:
        content = skill_file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"{skill_file}: cannot read file: {exc}"]

    metadata, parse_errors = parse_frontmatter(content, skill_file)
    errors.extend(parse_errors)
    if parse_errors:
        return errors

    name = metadata.get("name")
    description = metadata.get("description")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name):
        errors.append(f"{skill_file}: name must be lowercase kebab-case")
    elif name != path.name:
        errors.append(f"{skill_file}: name must match directory '{path.name}'")

    if not isinstance(description, str) or not description.strip():
        errors.append(f"{skill_file}: description must be a non-empty string")

    body = content.split("\n---", 1)[1].strip()
    if not body:
        errors.append(f"{skill_file}: instruction body must not be empty")
    if len(body.splitlines()) < 5:
        errors.append(f"{skill_file}: instructions appear too short")
    return errors


def main() -> int:
    if not SKILLS.is_dir():
        print("No skills/ directory found")
        return 1

    dirs = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    errors = [error for directory in dirs for error in validate(directory)]
    if not dirs:
        errors.append("No skill directories found")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1

    print(f"Validated {len(dirs)} skill(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

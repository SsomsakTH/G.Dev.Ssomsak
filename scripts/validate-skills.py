#!/usr/bin/env python3
"""Validate basic Agent Skills directory and SKILL.md metadata conventions."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def validate(path: Path) -> list[str]:
    errors = []
    skill_file = path / "SKILL.md"
    if not skill_file.is_file():
        return [f"{path}: missing SKILL.md"]
    content = skill_file.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        return [f"{skill_file}: missing YAML frontmatter"]
    parts = content.split("---", 2)
    if len(parts) < 3:
        return [f"{skill_file}: malformed YAML frontmatter"]
    try:
        import yaml
        metadata = yaml.safe_load(parts[1]) or {}
    except ImportError:
        metadata = {}
        for key in ("name", "description"):
            if not re.search(rf"(?m)^{key}:\s*.+$", parts[1]):
                errors.append(f"{skill_file}: missing {key} metadata")
    except Exception as exc:
        return [f"{skill_file}: invalid YAML: {exc}"]
    if metadata:
        name, description = metadata.get("name"), metadata.get("description")
        if not isinstance(name, str) or not NAME_RE.fullmatch(name):
            errors.append(f"{skill_file}: name must be lowercase kebab-case")
        elif name != path.name:
            errors.append(f"{skill_file}: name must match directory '{path.name}'")
        if not isinstance(description, str) or not description.strip():
            errors.append(f"{skill_file}: description must be non-empty")
    if len(content.splitlines()) < 8:
        errors.append(f"{skill_file}: instructions appear too short")
    return errors

def main() -> int:
    if not SKILLS.is_dir():
        print("No skills/ directory found")
        return 1
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    errors = [e for d in dirs for e in validate(d)]
    if not dirs:
        errors.append("No skill directories found")
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors))
        return 1
    print(f"Validated {len(dirs)} skill(s).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

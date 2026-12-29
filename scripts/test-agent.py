#!/usr/bin/env python3
"""Minimal agent scaffold smoke test."""
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parents[1]
    required = [root / "README.md", root / "skills", root / "agents"]
    missing = [str(path.relative_to(root)) for path in required if not path.exists()]
    if missing:
        print("Missing: " + ", ".join(missing))
        return 1
    print("Project scaffold smoke test passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

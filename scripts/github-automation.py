#!/usr/bin/env python3
"""Safe GitHub automation preflight; intentionally performs no remote writes."""
import os

def main() -> int:
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if not token:
        print("GitHub credentials not configured. No remote action performed.")
        return 0
    print("GitHub credential detected (value hidden).")
    print("This scaffold does not perform remote writes; configure a reviewed workflow first.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

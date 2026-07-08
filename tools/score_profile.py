#!/usr/bin/env python3
"""Score a Machine School profile JSON file."""

from __future__ import annotations

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from machine_school.progress import score_profile


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python tools/score_profile.py <profile.json>", file=sys.stderr)
        return 2

    path = Path(argv[1])

    try:
        profile = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: file not found: {path}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON in {path}: {exc}", file=sys.stderr)
        return 1

    summary = score_profile(profile)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

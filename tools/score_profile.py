#!/usr/bin/env python3
"""Score a Machine School profile JSON file."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from machine_school.progress import score_profile, validate_profile_dimensions


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Score a Machine School profile JSON file.")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="print the score summary as JSON")
    output.add_argument("--markdown", action="store_true", help="print the score summary as Markdown")
    parser.add_argument("profile", help="path to a Machine Profile JSON file")
    return parser


def _format_text(summary: dict[str, object]) -> str:
    strongest = "\n".join(
        f"  - {dimension}: {points}" for dimension, points in summary["strongest_dimensions"]
    )
    weakest = "\n".join(
        f"  - {dimension}: {points}" for dimension, points in summary["weakest_dimensions"]
    )
    return "\n".join(
        [
            f"Machine School profile: {summary['handle']}",
            f"Claimed rank: {summary['claimed_rank']}",
            f"Suggested rank: {summary['suggested_rank']}",
            f"Total points: {summary['total_points']}",
            f"Proofs: {summary['proof_count']}",
            f"Capstones: {summary['capstone_count']}",
            "",
            "Strongest dimensions:",
            strongest,
            "",
            "Weakest dimensions:",
            weakest,
        ]
    )


def _format_markdown(summary: dict[str, object]) -> str:
    lines = [
        "# Machine Profile Score",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| Handle | {summary['handle']} |",
        f"| Claimed rank | {summary['claimed_rank']} |",
        f"| Suggested rank | {summary['suggested_rank']} |",
        f"| Total points | {summary['total_points']} |",
        f"| Proofs | {summary['proof_count']} |",
        f"| Capstones | {summary['capstone_count']} |",
        "",
        "## Strongest Dimensions",
        "",
        "| Dimension | Points |",
        "| --- | ---: |",
    ]
    lines.extend(
        f"| {dimension} | {points} |" for dimension, points in summary["strongest_dimensions"]
    )
    lines.extend(
        [
            "",
            "## Weakest Dimensions",
            "",
            "| Dimension | Points |",
            "| --- | ---: |",
        ]
    )
    lines.extend(f"| {dimension} | {points} |" for dimension, points in summary["weakest_dimensions"])
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv[1:])
    path = Path(args.profile)

    try:
        profile = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: file not found: {path}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON in {path}: {exc}", file=sys.stderr)
        return 1

    errors = validate_profile_dimensions(profile)
    if errors:
        if args.json:
            print(json.dumps({"ok": False, "errors": errors}, indent=2))
        else:
            print("error: invalid profile dimensions", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
        return 1

    summary = score_profile(profile)
    if args.json:
        print(json.dumps(summary, indent=2))
    elif args.markdown:
        print(_format_markdown(summary))
    else:
        print(_format_text(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

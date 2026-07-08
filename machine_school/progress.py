"""Progress scoring helpers for Machine School profiles.

This module is intentionally small and dependency-free. It is not the final
platform; it is Pass 1 scaffolding for turning the mastery system into
machine-readable data.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


DIMENSIONS: tuple[str, ...] = (
    "Logic and Mathematics",
    "Programming",
    "Linux and Operating Systems",
    "C, C++, and Assembly",
    "Computer Architecture",
    "Networks and Protocols",
    "Signals and RF",
    "Security and Verification",
    "Simulation and Numerical Credibility",
    "Research and Technical Writing",
    "Toolmaking and Automation",
    "Teaching and Review",
)


@dataclass(frozen=True)
class Rank:
    name: str
    minimum_points: int
    minimum_proofs: int
    minimum_capstones: int = 0


RANKS: tuple[Rank, ...] = (
    Rank("Null", 0, 0),
    Rank("Spark", 5, 1),
    Rank("Apprentice", 20, 3),
    Rank("Operator", 50, 6),
    Rank("Mechanist", 90, 10),
    Rank("Builder", 150, 15, 1),
    Rank("Engineer", 240, 24, 2),
    Rank("Systems Adept", 360, 36, 3),
    Rank("Architect", 520, 52, 4),
    Rank("Master", 750, 75, 5),
    Rank("Grandmaster", 1000, 100, 8),
)


def _points(profile: dict[str, Any]) -> dict[str, int]:
    raw_dimensions = profile.get("dimensions", {})
    points: dict[str, int] = {}

    for dimension in DIMENSIONS:
        value = raw_dimensions.get(dimension, 0)
        try:
            points[dimension] = max(0, int(value))
        except (TypeError, ValueError):
            points[dimension] = 0

    return points


def validate_profile_dimensions(profile: dict[str, Any]) -> list[str]:
    """Return validation errors for the profile dimension map.

    The scorer remains tolerant so internal tools can score partial data. The
    public CLI uses this stricter check to keep Machine Profile files complete
    and aligned with the published dimensions.
    """

    raw_dimensions = profile.get("dimensions")
    if not isinstance(raw_dimensions, dict):
        return ["dimensions must be an object"]

    known_dimensions = set(DIMENSIONS)
    errors: list[str] = []

    missing = [dimension for dimension in DIMENSIONS if dimension not in raw_dimensions]
    unknown = sorted(str(dimension) for dimension in raw_dimensions if dimension not in known_dimensions)

    if missing:
        errors.append("missing dimensions: " + ", ".join(missing))

    if unknown:
        errors.append("unknown dimensions: " + ", ".join(unknown))

    for dimension, value in raw_dimensions.items():
        if dimension not in known_dimensions:
            continue
        if isinstance(value, bool) or not isinstance(value, int):
            errors.append(f"{dimension}: points must be an integer")
        elif value < 0:
            errors.append(f"{dimension}: points must be greater than or equal to 0")

    return errors


def suggest_rank(total_points: int, proof_count: int, capstone_count: int) -> str:
    """Return the highest rank supported by the supplied evidence counts."""

    current = RANKS[0]

    for rank in RANKS:
        if (
            total_points >= rank.minimum_points
            and proof_count >= rank.minimum_proofs
            and capstone_count >= rank.minimum_capstones
        ):
            current = rank

    return current.name


def score_profile(profile: dict[str, Any]) -> dict[str, Any]:
    """Compute a compact progress summary for a Machine Profile JSON object."""

    points = _points(profile)
    proofs = profile.get("proofs", [])
    capstones = profile.get("capstones", [])

    proof_count = len(proofs) if isinstance(proofs, list) else 0
    capstone_count = len(capstones) if isinstance(capstones, list) else 0
    total_points = sum(points.values())

    weakest = sorted(points.items(), key=lambda item: (item[1], item[0]))[:3]
    strongest = sorted(points.items(), key=lambda item: (-item[1], item[0]))[:3]

    return {
        "handle": profile.get("handle", "unknown"),
        "claimed_rank": profile.get("rank", "Null"),
        "suggested_rank": suggest_rank(total_points, proof_count, capstone_count),
        "total_points": total_points,
        "proof_count": proof_count,
        "capstone_count": capstone_count,
        "strongest_dimensions": strongest,
        "weakest_dimensions": weakest,
    }

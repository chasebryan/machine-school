# Data Model

Machine School's data model begins with a learner profile.

## Core objects

### Profile

A profile identifies the learner, current rank, current track, dimensions, proofs, and capstones.

### Dimension

A dimension is a named skill vector with non-negative integer points.

### Proof

A proof is an inspectable artifact linked from the profile.

### Capstone

A capstone is a larger proof that integrates several dimensions.

## Files

```text
schemas/machine-profile.schema.json
examples/machine-profile.example.json
tools/score_profile.py
machine_school/progress.py
```

## Current scoring

The Pass 1 scorer calculates:

- total dimension points,
- proof count,
- capstone count,
- strongest dimensions,
- weakest dimensions,
- suggested rank.

This is intentionally simple. Later passes should add review weight, proof quality, track-specific requirements, and anti-gaming controls.

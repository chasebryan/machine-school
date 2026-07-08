# Machine Profile

A Machine Profile is the learner's public progress map.

It should show:

- current rank,
- current tracks,
- dimension scores,
- completed proofs,
- capstones,
- review status,
- next recommended challenges.

## Profile philosophy

The profile is not a vanity page. It is a technical map of evidence.

## Pass 1 profile format

Use the template in:

```text
templates/machine-profile.md
```

The machine-readable example and schema live in:

```text
examples/machine-profile.example.json
schemas/machine-profile.schema.json
```

Score and validate the example locally:

```bash
python tools/score_profile.py examples/machine-profile.example.json
python tools/score_profile.py --json examples/machine-profile.example.json
python tools/score_profile.py --markdown examples/machine-profile.example.json
```

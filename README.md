# Machine School

**From first principles to machine mastery.**

Machine School is a free open courseware project for learning every layer of the machine: logic, programming, Linux, operating systems, computer architecture, networks, signals, security, simulation, and technical research.

Public home: `school.nosuchmachine.net`

## What this repo contains

This repository is the source of truth for:

- the public Machine School website,
- the course catalog,
- the mastery/rank system,
- proof and capstone templates,
- profile schemas and scoring helpers,
- contribution guidelines,
- Pass 1 planning for the platform.

## Claim boundary

Machine School is not an accredited university and does not grant degrees. It provides free open courses, labs, projects, mastery paths, and portfolio proof systems for technical self-education.

## Pass 1 goal

Pass 1 makes the project usable as a static open-courseware site:

- MkDocs-based website scaffold.
- Public custom domain configuration for `school.nosuchmachine.net`.
- Mastery dimensions, rank ladder, proofs, and grandmaster path.
- Initial track and course skeletons.
- Templates for machine profiles, proof reports, courses, and capstones.
- Machine-readable profile schema and simple progress scorer.
- GitHub Pages deployment workflow.
- Roadmap issues for the next build passes.

## Local development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Then open the local MkDocs site printed by the command.

## Score an example profile

```bash
python tools/score_profile.py examples/machine-profile.example.json
python tools/score_profile.py --json examples/machine-profile.example.json
python tools/score_profile.py --markdown examples/machine-profile.example.json
```

## License

Unless otherwise noted:

- Courseware, documentation, rubrics, and written educational content are released under Creative Commons Attribution-ShareAlike 4.0 International.
- Source code, scripts, examples, and configuration files are released under Apache License 2.0.

See [LICENSE.md](LICENSE.md).

# Status

Machine School is in early public-courseware construction. It is usable as a repository and static site foundation, but most courses are still draft or skeleton material.

Machine School is not an accredited university and does not grant degrees. Progress here means public evidence of skill, not academic credit.

## What works now

- MkDocs site structure and navigation.
- GitHub Actions workflow for GitHub Pages deployment.
- Custom-domain repository files for `school.nosuchmachine.net`.
- Course catalog and track structure.
- Mastery dimensions, ranks, proofs, and assessment rubric.
- Machine Profile JSON schema and example profile.
- Python helper for scoring a profile with text, JSON, and Markdown output.
- Templates for proof reports, capstones, profiles, and course proposals.

## Still skeleton-only

- Most course lessons and labs need complete learner-ready drafts.
- Review workflow is documented but not yet supported by a platform.
- Leaderboards and public proof galleries are future features.
- Machine Profile validation is still local CLI tooling, not a hosted service.
- Certificates, if added later, must remain clearly non-accredited.

## What a beginner can do today

1. Read [Getting Started](getting-started.md).
2. Choose [Linux Foundations](courses/linux-foundations/index.md) as the first course.
3. Create a personal repository for proof reports.
4. Copy the Machine Profile template from `templates/machine-profile.md`.
5. Complete the first available labs and record commands, outputs, mistakes, and fixes.
6. Score the example profile locally:

```bash
python tools/score_profile.py examples/machine-profile.example.json
```

## Planned next

- Finish Linux Foundations as the first complete draft course.
- Build out C Foundations with safe local programming labs.
- Add proof examples for beginner submissions.
- Add more proof examples and profile review guidance.
- Add review checklists for course maintainers.

## Report problems

Use GitHub issues for:

- broken links,
- build failures,
- unclear lessons,
- unsafe or destructive commands,
- incorrect technical claims,
- claim-boundary problems,
- missing license attribution.

When reporting a lesson or lab problem, include the page path, command or section, expected result, actual result, and operating system.

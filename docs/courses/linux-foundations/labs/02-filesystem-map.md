# Lab 2: Filesystem Map

## Task

Build a small directory tree and document it with reproducible commands.

## Safety Boundary

Create and modify files only under `$HOME/machine-school/linux-foundations/data/filesystem-map`. Do not run recursive commands outside that directory.

## Required Artifact

Create:

```text
proofs/02-filesystem-map.md
```

## Reproduction Steps

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p data/filesystem-map/notes data/filesystem-map/reports data/filesystem-map/archive
printf 'alpha\n' > data/filesystem-map/notes/alpha.txt
printf 'beta\n' > data/filesystem-map/notes/beta.txt
cp data/filesystem-map/notes/alpha.txt data/filesystem-map/reports/alpha-copy.txt
find data/filesystem-map -maxdepth 3 -print | sort
stat data/filesystem-map/notes/alpha.txt
```

Optional if installed:

```bash
tree data/filesystem-map
```

## Proof Report Requirements

- Directory creation commands.
- Sorted `find` output.
- One `stat` output excerpt.
- A diagram or indented tree of the directory structure.
- Explanation of one absolute path and one relative path.
- Confirmation that all work stayed inside the lab directory.

## Dimension Rewards

- Linux and Operating Systems: 3
- Research and Technical Writing: 1

## Review Checklist

- The tree has at least three directories and three files.
- The map can be reproduced from the commands.
- Paths are quoted where variables are used.
- No destructive recursive command appears in the report.

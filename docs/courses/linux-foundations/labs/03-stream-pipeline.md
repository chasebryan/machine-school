# Lab 3: Stream Pipeline

## Task

Create a text dataset and process it with a pipeline that filters, selects, sorts, and counts data.

## Safety Boundary

Use only files under `$HOME/machine-school/linux-foundations/data/streams-lab`. Do not process private logs or system files.

## Required Artifact

Create:

```text
proofs/03-stream-pipeline.md
```

## Reproduction Steps

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p data/streams-lab
printf 'tool,kind,status\nsh,shell,present\nbash,shell,optional\ngit,vcs,present\ncc,compiler,unknown\npython3,language,present\n' > data/streams-lab/tools.csv
cat data/streams-lab/tools.csv
grep 'present' data/streams-lab/tools.csv
grep 'present' data/streams-lab/tools.csv | cut -d ',' -f 1 | sort
cut -d ',' -f 2 data/streams-lab/tools.csv | tail -n +2 | sort | uniq -c
```

Save one result:

```bash
grep 'present' data/streams-lab/tools.csv | cut -d ',' -f 1 | sort > data/streams-lab/present-tools.txt
```

## Proof Report Requirements

- Original dataset.
- At least three pipelines.
- Output from each pipeline.
- Explanation of each command in the longest pipeline.
- One limitation of the pipeline.
- Saved output file path and contents.

## Dimension Rewards

- Linux and Operating Systems: 3
- Toolmaking and Automation: 2
- Research and Technical Writing: 1

## Review Checklist

- Pipeline order is sensible.
- `sort` appears before `uniq -c` when counting duplicates.
- The learner explains standard input and output.
- The report does not process private or sensitive files.

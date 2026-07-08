# Lab 1: Terminal Transcript

## Task

Create a short transcript that proves you can orient yourself in a terminal and explain what the commands show.

## Safety Boundary

Run commands only from `$HOME/machine-school/linux-foundations`. Do not publish tokens, private hostnames, or private directory names if your output contains them.

## Required Artifact

Create:

```text
proofs/01-terminal-transcript.md
```

## Reproduction Steps

1. Open a terminal.
2. Change to the course directory.
3. Run the commands from [Lesson 1](../lessons/01-terminal.md).
4. Copy the command output into the proof report.
5. Add short explanations below the output.

Minimum command set:

```bash
pwd
whoami
id
uname -a
date -u
command -v sh
command -v git
printf '%s\n' "$SHELL"
```

## Proof Report Requirements

- Working directory.
- Current user and shell.
- At least six command outputs.
- Two observations in your own words.
- One common mistake and how you avoided it.
- Date of the transcript.

## Dimension Rewards

- Linux and Operating Systems: 2
- Research and Technical Writing: 1

## Review Checklist

- Commands are visible.
- Output is included or summarized accurately.
- Private values are redacted where needed.
- The learner explains what at least two commands mean.
- The report does not claim academic credit or degree status.

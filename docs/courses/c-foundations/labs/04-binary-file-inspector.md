# Lab 4: Binary File Inspector

## Task

Draft a binary file inspector that reports file size, first bytes, printable-byte count, and simple local format clues.

## Safety Boundary

Inspect only learner-created files. Do not inspect credentials, private documents, disk devices, browser profiles, or files from other users.

## Required Artifact

Create:

```text
src/bininspect.c
proofs/04-binary-file-inspector.md
```

## Reproduction Steps

```bash
printf 'MSCH\001\002\003text\n' > data/bininspect-sample.bin
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/bininspect.c -o build/bininspect
./build/bininspect data/bininspect-sample.bin
```

## Proof Report Requirements

- Source code.
- Compile command.
- Output for the sample file.
- Explanation of each reported field.
- Missing-file test.
- Limitations and false-positive risks.

## Dimension Rewards

- Programming: 5
- C, C++, and Assembly: 6
- Research and Technical Writing: 2

## Review Checklist

- The inspector is read-only.
- It does not claim to identify formats with certainty.
- It handles short files.
- It reports errors clearly.

# Lab 3: Hex Dumper

## Task

Draft a local hex dumper that reads a learner-created file and prints offsets, hexadecimal bytes, and printable ASCII hints.

## Safety Boundary

Use only benign local files created for the lab. Do not run the tool against private files, credentials, disks, devices, or files from other users.

## Required Artifact

Create:

```text
src/hexdump-mini.c
proofs/03-hex-dumper.md
```

## Reproduction Steps

```bash
printf 'Machine School\n' > data/hex-sample.bin
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/hexdump-mini.c -o build/hexdump-mini
./build/hexdump-mini data/hex-sample.bin
```

## Proof Report Requirements

- Source code.
- Compile command.
- Output for `data/hex-sample.bin`.
- Explanation of byte offsets.
- Error output for a missing file.
- Current limitations.

## Dimension Rewards

- Programming: 5
- C, C++, and Assembly: 6
- Linux and Operating Systems: 1
- Research and Technical Writing: 2

## Review Checklist

- The tool opens files read-only.
- Output is bounded and readable.
- Errors are handled.
- The proof uses only benign sample input.

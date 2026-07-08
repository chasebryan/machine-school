# Lab 5: Safe Memory Debugging

## Task

Debug a toy local C program with a memory mistake, record the evidence, fix the bug, and retest.

## Safety Boundary

Use only toy code created for this lab. Do not attach debuggers to real services, other users' processes, production programs, or unknown binaries.

## Required Artifact

Create:

```text
src/memory-debug.c
proofs/05-safe-memory-debugging.md
```

## Reproduction Steps

Use a small local bug such as an off-by-one read in a fixed array. Compile with warnings and, if supported, AddressSanitizer:

```bash
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g -fsanitize=address src/memory-debug.c -o build/memory-debug
./build/memory-debug
```

If sanitizers are unavailable, use compiler warnings, careful prints, or a local debugger.

## Proof Report Requirements

- Buggy source excerpt.
- Tool command.
- Diagnostic output or reasoning trace.
- Fixed source excerpt.
- Retest output.
- Explanation of why the fixed accesses are in bounds.

## Dimension Rewards

- Programming: 5
- C, C++, and Assembly: 6
- Research and Technical Writing: 2

## Review Checklist

- The exercise uses toy local code.
- The report focuses on correctness and memory safety.
- The fixed code compiles cleanly.
- The report avoids exploit guidance.

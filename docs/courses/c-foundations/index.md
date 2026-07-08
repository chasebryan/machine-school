# C Foundations

**Status:** Pass 2 draft structure in progress

## Goal

Teach memory-aware programming through small command-line tools.

## Prerequisites

Linux Foundations or equivalent terminal comfort.

## Course map

Start with [Setup](setup.md). The first two labs are ready for beginner trials; later labs are draft briefs that need review and expansion.

| Module | Lesson | Lab |
| --- | --- | --- |
| 1 | [Compilation](lessons/01-compilation.md) | [Hello, Compiler](labs/01-hello-compiler.md) |
| 2 | [Types and Representation](lessons/02-types-representation.md) | [Line Counter](labs/02-line-counter.md) |
| 3 | [Pointers and Arrays](lessons/03-pointers-arrays.md) | [Hex Dumper](labs/03-hex-dumper.md) |
| 4 | [Strings and Buffers](lessons/04-strings-buffers.md) | Draft lab practice |
| 5 | [Structs](lessons/05-structs.md) | Draft lab practice |
| 6 | [Files](lessons/06-files.md) | [Binary File Inspector](labs/04-binary-file-inspector.md) |
| 7 | [Error Handling](lessons/07-errors.md) | Draft lab practice |
| 8 | [Debugging](lessons/08-debugging.md) | [Safe Memory Debugging](labs/05-safe-memory-debugging.md) |

## Required proofs

- Compile and explain a minimal C program.
- Write a line counter.
- Write a hex dumper.
- Write a binary file inspector.
- Debug and fix a memory-related bug in a safe local exercise.

## Dimension rewards

Programming, C, C++, and Assembly, Linux and Operating Systems, Toolmaking and Automation.

## Boss lab

Build a small forensic file scanner that reports file size, byte frequency, printable strings, and simple format clues.

See [Capstone](capstone.md) and [Rubric](rubric.md).

Build a documented C command-line tool with tests, manual page, and failure-mode notes.

## Completion standard

The course is complete when the learner can link to every required proof and explain the capstone without relying on hidden steps.

## Safety standard

All programs must run locally against learner-created files or explicitly provided benign samples. Labs must not include exploit development, credential access, malware behavior, persistence, evasion, or instructions for attacking real systems.

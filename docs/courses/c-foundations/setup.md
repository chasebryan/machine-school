# C Foundations Setup

## Goal

Prepare a local C programming workspace with compiler warnings, reproducible commands, and safe test files.

## Required tools

Check for a compiler and build helpers:

```bash
command -v cc
cc --version 2>/dev/null | head -n 1 || true
command -v make
command -v git
command -v python3
```

Optional debugging tools:

```bash
command -v gdb
command -v lldb
command -v valgrind
```

Do not install packages during this setup unless you understand your package manager and have permission to modify the machine.

## Working directory

```bash
mkdir -p "$HOME/machine-school/c-foundations"
cd "$HOME/machine-school/c-foundations"
mkdir -p src build tests proofs data
```

Keep all compiled programs and test files inside this directory.

## Default compile command

Use this baseline unless a lab says otherwise:

```bash
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/program.c -o build/program
```

Warnings are part of the lesson. A beginner C proof should explain warnings instead of hiding them.

## Required setup proof

Create `proofs/setup.md` with:

- operating system,
- compiler path and version,
- working directory,
- optional debugger availability,
- one short note about how you will keep file inputs local and safe.

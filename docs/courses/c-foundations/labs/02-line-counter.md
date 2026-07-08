# Lab 2: Line Counter

## Task

Write a C program that counts newline-terminated lines from standard input or from one named file.

## Safety Boundary

Read only learner-created text files under `$HOME/machine-school/c-foundations/data`. Do not scan private files, credentials, device files, or system directories.

## Required Artifact

Create:

```text
src/linecount.c
build/linecount
proofs/02-line-counter.md
data/lines-sample.txt
```

## Reproduction Steps

Create test data:

```bash
cd "$HOME/machine-school/c-foundations"
printf 'alpha\nbeta\ngamma\n' > data/lines-sample.txt
```

Implement `src/linecount.c` with this behavior:

- no arguments: read standard input,
- one argument: open that file and read it,
- more than one argument: print usage to standard error and exit nonzero,
- on open failure: print an error and exit nonzero,
- output exactly one line count followed by a newline.

Compile:

```bash
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/linecount.c -o build/linecount
```

Test:

```bash
./build/linecount data/lines-sample.txt
printf 'one\ntwo\n' | ./build/linecount
./build/linecount data/missing.txt
```

Suggested algorithm:

1. Choose `stdin` or an opened file.
2. Read characters with `fgetc`.
3. Increment a counter for each `'\n'`.
4. Check `ferror`.
5. Close the file if the program opened it.
6. Print the count with `printf("%lu\n", count)` or another justified integer type.

## Proof Report Requirements

- Source code.
- Compile command.
- Successful file-input test.
- Successful standard-input test.
- Missing-file failure test.
- Explanation of how errors are handled.
- One limitation, such as how the program treats a final line without a newline.

## Dimension Rewards

- Programming: 5
- C, C++, and Assembly: 5
- Linux and Operating Systems: 2
- Toolmaking and Automation: 2
- Research and Technical Writing: 2

## Review Checklist

- The program compiles cleanly with the required warnings.
- Standard input and file input both work.
- Missing-file behavior is clear and nonzero.
- The learner explains the newline-counting definition.
- The program only reads local benign files.

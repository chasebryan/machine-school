# Lab 1: Hello, Compiler

## Task

Write, compile, run, and explain a minimal C program.

## Safety Boundary

Work only inside `$HOME/machine-school/c-foundations`. The program must only print text and exit.

## Required Artifact

Create:

```text
proofs/01-hello-compiler.md
src/hello.c
build/hello
```

## Reproduction Steps

```bash
cd "$HOME/machine-school/c-foundations"
cat > src/hello.c <<'C'
#include <stdio.h>

int main(void) {
    puts("hello, compiler");
    return 0;
}
C
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/hello.c -o build/hello
./build/hello
printf 'exit status: %s\n' "$?"
```

Then intentionally introduce one harmless warning, compile, record the warning, and fix it. One option is to add an unused local variable inside `main`, compile, then remove it.

## Proof Report Requirements

- Source code.
- Compiler path and version.
- Compile command.
- Program output.
- Exit status.
- Warning experiment and fix.
- Explanation of `#include`, `main`, `puts`, `return 0`, and each compiler flag.

## Dimension Rewards

- Programming: 3
- C, C++, and Assembly: 3
- Linux and Operating Systems: 1
- Research and Technical Writing: 1

## Review Checklist

- The program compiles with the required warnings enabled.
- The final compile has no warnings.
- The output is shown.
- The learner explains the difference between source and executable.
- The report does not claim degree credit.

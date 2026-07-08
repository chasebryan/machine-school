# Lesson 1: Compilation

## Goal

Compile, run, and explain a minimal C program using explicit compiler warnings.

## Key Concepts

- C source files are text files usually ending in `.c`.
- Compilation translates source code into object code.
- Linking combines object code with libraries into an executable.
- Warnings catch many beginner mistakes before runtime.
- Exit status communicates success or failure to the shell.

## Commands To Try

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

## Expected Observations

- The compiler creates an executable in `build/`.
- `puts` writes a line to standard output.
- `main` returns an integer status to the operating system.
- A successful command usually exits with status `0`.

## Common Mistakes

- Compiling into the source directory by accident.
- Ignoring warnings.
- Forgetting `#include <stdio.h>` before using `puts`.
- Confusing the source file with the executable.

## Required Proof

Submit the source code, compile command, program output, exit status, and a paragraph explaining each compiler flag.

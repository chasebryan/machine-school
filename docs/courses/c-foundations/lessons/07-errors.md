# Lesson 7: Error Handling

## Goal

Use return values, exit statuses, and error messages to make C tools understandable when they fail.

## Key Concepts

- Many C library functions signal failure through return values.
- `errno` is meaningful only for functions documented to set it.
- `perror` and `strerror` turn error numbers into messages.
- Command-line tools should write errors to standard error.
- A useful failure mode is part of program design.

## Commands To Try

```bash
cat > src/errors.c <<'C'
#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *fp = fopen("data/does-not-exist.txt", "r");
    if (fp == NULL) {
        fprintf(stderr, "open failed: %s\n", strerror(errno));
        return 1;
    }
    fclose(fp);
    return 0;
}
C
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/errors.c -o build/errors
./build/errors
printf 'exit status: %s\n' "$?"
```

## Expected Observations

- The program reports the missing file on standard error.
- The exit status is nonzero when the program fails.
- `strerror(errno)` should be used close to the failing call.

## Common Mistakes

- Printing success after a failed operation.
- Returning `0` after an error.
- Checking `errno` when no failure occurred.
- Hiding useful context from error messages.

## Required Proof

Submit source, failure output, exit status, and an explanation of why the nonzero status matters.

# Lesson 6: Files

## Goal

Open, read, write, and close local files while checking errors.

## Key Concepts

- `FILE *` is a standard I/O stream.
- `fopen` can fail and must be checked.
- Text and binary modes have different portability concerns.
- `fread` and `fwrite` return counts that must be checked.
- Programs should operate on learner-created files in this course.

## Commands To Try

```bash
printf 'alpha\nbeta\n' > data/sample.txt
cat > src/read-file.c <<'C'
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data/sample.txt", "r");
    if (fp == NULL) {
        perror("data/sample.txt");
        return 1;
    }

    char line[128];
    while (fgets(line, sizeof line, fp) != NULL) {
        fputs(line, stdout);
    }

    if (fclose(fp) != 0) {
        perror("fclose");
        return 1;
    }
    return 0;
}
C
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/read-file.c -o build/read-file
./build/read-file
```

## Expected Observations

- `fopen` returns `NULL` on failure.
- `fgets` reads one line or partial line at a time.
- `perror` includes a system error message.

## Common Mistakes

- Not checking `fopen`.
- Reading into a buffer without a size.
- Ignoring short reads and write failures.
- Testing only with one perfect input file.

## Required Proof

Submit source, successful output, and one deliberate missing-file run that shows error handling.

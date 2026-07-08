# Lesson 5: Structs

## Goal

Group related values with `struct` and inspect the difference between fields and object size.

## Key Concepts

- A struct groups named fields.
- Field order can affect padding.
- `sizeof` a struct may be larger than the sum of its fields.
- Structs can be passed by value or by pointer.
- Binary layout should not be assumed portable without care.

## Commands To Try

```bash
cat > src/structs.c <<'C'
#include <stdio.h>

struct tool {
    const char *name;
    int present;
    unsigned score;
};

int main(void) {
    struct tool t = {"cc", 1, 10};
    printf("tool=%s present=%d score=%u\n", t.name, t.present, t.score);
    printf("sizeof struct tool=%zu\n", sizeof t);
    return 0;
}
C
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/structs.c -o build/structs
./build/structs
```

## Expected Observations

- Fields are accessed with `.` on a struct object.
- `sizeof` includes padding if the compiler adds it.
- A string field can be a pointer to string storage, not the bytes themselves.

## Common Mistakes

- Assuming struct memory layout is a file format.
- Forgetting to initialize fields.
- Confusing `.` and `->`.
- Comparing structs directly with `==`, which C does not allow.

## Required Proof

Submit source, output, and one explanation of padding or field access.

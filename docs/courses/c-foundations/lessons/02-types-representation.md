# Lesson 2: Types and Representation

## Goal

Observe how C types occupy memory and how integer choices affect program behavior.

## Key Concepts

- `sizeof` reports storage size in bytes.
- C integer types have implementation-defined sizes within standard limits.
- Signed and unsigned arithmetic have different rules.
- `<stdint.h>` provides fixed-width integer names when available.
- Representation observations must name the compiler and platform.

## Commands To Try

Create an inspection program:

```bash
cat > src/types.c <<'C'
#include <limits.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    printf("sizeof(char)=%zu\n", sizeof(char));
    printf("sizeof(int)=%zu\n", sizeof(int));
    printf("sizeof(long)=%zu\n", sizeof(long));
    printf("sizeof(void*)=%zu\n", sizeof(void *));
    printf("INT_MIN=%d\n", INT_MIN);
    printf("INT_MAX=%d\n", INT_MAX);
    printf("uint32_t bytes=%zu\n", sizeof(uint32_t));
    return 0;
}
C
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/types.c -o build/types
./build/types
```

## Expected Observations

- Type sizes may differ across platforms.
- Pointer size reflects the target architecture and ABI.
- `sizeof` uses `%zu` because it returns `size_t`.
- Fixed-width types make binary formats easier to reason about.

## Common Mistakes

- Assuming `int` is always 32 bits without checking.
- Printing `sizeof` with `%d`.
- Mixing signed and unsigned values without intent.
- Treating representation notes as universal instead of platform-specific.

## Required Proof

Submit compiler version, program source, output, and three observations about your platform's type sizes.

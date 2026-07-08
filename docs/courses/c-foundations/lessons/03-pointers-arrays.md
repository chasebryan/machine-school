# Lesson 3: Pointers and Arrays

## Goal

Understand addresses, pointer dereferencing, array indexing, and bounds discipline.

## Key Concepts

- A pointer stores an address.
- `&x` takes the address of `x`; `*p` accesses the object pointed to by `p`.
- Arrays contain contiguous elements.
- Array indexing does not perform automatic bounds checks.
- Pointer examples must stay inside valid objects.

## Commands To Try

```bash
cat > src/pointers.c <<'C'
#include <stdio.h>

int main(void) {
    int values[] = {10, 20, 30};
    int *p = &values[0];

    printf("values[0]=%d\n", values[0]);
    printf("*p=%d\n", *p);
    printf("values[2]=%d\n", values[2]);
    printf("array length=%zu\n", sizeof values / sizeof values[0]);
    return 0;
}
C
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/pointers.c -o build/pointers
./build/pointers
```

## Expected Observations

- `p` points at the first array element.
- `sizeof values / sizeof values[0]` works only where the array object is still in scope.
- The program reads only valid array elements.

## Common Mistakes

- Reading past the end of an array.
- Returning a pointer to a local variable.
- Confusing a pointer value with the value it points to.
- Assuming pointer examples are safe if they merely compile.

## Required Proof

Submit source, output, and an explanation of why each array access is in bounds.

# Lesson 4: Strings and Buffers

## Goal

Handle C strings as NUL-terminated byte arrays with explicit buffer sizes.

## Key Concepts

- A C string ends at the first `'\0'` byte.
- Buffers must have space for content and the terminator.
- `fgets` reads at most the buffer size minus one characters.
- `snprintf` reports how much it wanted to write.
- Unsafe string handling is a correctness problem before it is a security topic.

## Commands To Try

```bash
cat > src/string-demo.c <<'C'
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[16] = "Machine";
    char message[32];
    int needed = snprintf(message, sizeof message, "hello, %s", name);

    printf("name length=%zu\n", strlen(name));
    printf("message=%s\n", message);
    printf("needed=%d buffer=%zu\n", needed, sizeof message);
    return 0;
}
C
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/string-demo.c -o build/string-demo
./build/string-demo
```

## Expected Observations

- `strlen` does not count the terminator.
- `sizeof message` is the full buffer size in this scope.
- `snprintf` prevents writing beyond the buffer when used correctly.

## Common Mistakes

- Forgetting the terminator byte.
- Using `sizeof` on a pointer and expecting the original array size.
- Using input functions without a size limit.
- Treating truncation as success without checking.

## Required Proof

Submit the program, output, and a note explaining how the buffer size is enforced.

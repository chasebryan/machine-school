# Lesson 8: Debugging

## Goal

Use compiler warnings and local debugging tools to find beginner C mistakes safely.

## Key Concepts

- Warnings are the first debugging tool.
- A debugger can inspect local program state.
- Sanitizers can detect some memory mistakes at runtime.
- Debugging exercises must use local toy programs, not real targets.
- A good debug note records hypothesis, evidence, fix, and retest.

## Commands To Try

Compile with warnings:

```bash
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g src/hello.c -o build/hello
```

If supported, try AddressSanitizer on a local exercise:

```bash
cc -std=c17 -Wall -Wextra -Wpedantic -O0 -g -fsanitize=address src/hello.c -o build/hello-asan
./build/hello-asan
```

If `gdb` is installed:

```bash
gdb --batch -ex run -ex bt --args ./build/hello
```

## Expected Observations

- Clean warnings are easier to defend than silent assumptions.
- Sanitizer support depends on compiler and platform.
- Batch debugger commands can produce reproducible debug output.

## Common Mistakes

- Treating warning-free compilation as proof that logic is correct.
- Debugging a different binary than the one just compiled.
- Publishing sensitive real program inputs in a debug transcript.
- Copying exploit-oriented debugging material into beginner labs.

## Required Proof

Submit one debugging transcript with compiler command, tool output, issue found or checked, fix if needed, and retest result.

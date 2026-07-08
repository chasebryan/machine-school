# Lesson 7: Shell Scripting

## Goal

Write a small shell script that runs predictable read-only commands and produces a reproducible report.

## Key Concepts

- A script is a text file interpreted by a shell.
- A shebang chooses the interpreter when the script is executed directly.
- Quoting variables prevents word splitting and glob surprises.
- Exit status tells later commands whether something succeeded.
- Scripts should make their safety boundary obvious.

## Commands To Try

Create a script:

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p scripts
cat > scripts/hello-system.sh <<'SCRIPT'
#!/usr/bin/env sh
set -eu

printf 'date_utc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
printf 'user=%s\n' "$(whoami)"
printf 'working_directory=%s\n' "$(pwd)"
printf 'kernel=%s\n' "$(uname -s)"
SCRIPT
chmod u+x scripts/hello-system.sh
```

Run it:

```bash
scripts/hello-system.sh
sh scripts/hello-system.sh
```

Capture output:

```bash
scripts/hello-system.sh > transcripts/hello-system.txt
cat transcripts/hello-system.txt
```

## Expected Observations

- The shebang allows direct execution after execute permission is added.
- `sh script-name` works even without execute permission because `sh` opens the file.
- `set -eu` makes unset variables and failed commands easier to notice.
- Command substitution inserts command output into another command.

## Common Mistakes

- Forgetting to quote variables.
- Assuming every machine has Bash-specific features.
- Writing scripts that change system state without warning.
- Capturing reports that contain secrets or private paths without review.

## Required Proof

Submit a shell scripting proof with:

- the script source,
- the command used to run it,
- captured output,
- one explanation of a quoting choice,
- one safety statement about what the script does not modify.

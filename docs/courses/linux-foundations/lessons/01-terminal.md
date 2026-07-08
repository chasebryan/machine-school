# Lesson 1: Terminal Orientation

## Goal

Use a terminal to identify where you are, who you are, what shell is running, and where commands come from.

## Key Concepts

- A shell reads commands and starts programs.
- The prompt is context, not the command itself.
- The current working directory controls relative paths.
- Commands are found through `PATH`.
- Standard output and standard error are separate streams, even when they appear in the same terminal.

## Commands To Try

Run these from your course directory:

```bash
pwd
whoami
id
uname -a
date -u
printf 'hello from Machine School\n'
command -v sh
command -v bash
printf '%s\n' "$SHELL"
printf '%s\n' "$PATH"
```

Create a tiny command log:

```bash
printf 'command,observation\n' > transcripts/terminal-notes.csv
printf 'pwd,prints the current directory\n' >> transcripts/terminal-notes.csv
cat transcripts/terminal-notes.csv
```

## Expected Observations

- `pwd` prints an absolute directory path.
- `whoami` and `id` identify the current user in different levels of detail.
- `command -v` prints the path that will be executed for a command.
- `$PATH` is a colon-separated search list.
- `printf` gives predictable output and is better for scripts than relying on shell-specific `echo` behavior.

## Common Mistakes

- Copying the prompt character, such as `$`, as part of the command.
- Running commands from an unexpected directory.
- Assuming every shell is Bash.
- Publishing full `$PATH` or shell output without checking whether it reveals private directory names.

## Required Proof

Submit a terminal transcript or report that includes:

- the commands above,
- your working directory,
- your shell,
- one command path found with `command -v`,
- two observations in your own words,
- one mistake you made or one mistake you know to avoid.

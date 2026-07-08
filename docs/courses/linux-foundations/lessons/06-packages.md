# Lesson 6: Packages and Environments

## Goal

Identify installed tools and package-manager context without changing package state.

## Key Concepts

- Distributions use different package managers.
- `command -v` answers whether a command is available through `PATH`.
- Version commands help make reports reproducible.
- Package inventory is read-only when it lists state instead of installing or removing software.
- Environment variables can contain secrets and must be handled carefully.

## Commands To Try

Identify common tools:

```bash
command -v sh
command -v bash
command -v python3
command -v git
command -v cc
command -v gcc
command -v clang
```

Record versions where available:

```bash
sh --version 2>/dev/null || true
bash --version 2>/dev/null | head -n 1 || true
python3 --version 2>/dev/null || true
git --version 2>/dev/null || true
cc --version 2>/dev/null | head -n 1 || true
```

Inspect package-manager presence:

```bash
command -v dpkg-query
command -v rpm
command -v pacman
command -v apk
command -v brew
```

## Expected Observations

- Not every system has every compiler or package manager.
- Some version commands write to standard error, so scripts may need `2>/dev/null`.
- `command -v` is safer for scripts than assuming a path.
- Read-only inventory commands are appropriate for this course; install/remove commands are not.

## Common Mistakes

- Running package install commands just to follow a lesson.
- Publishing environment variables without redaction.
- Assuming Ubuntu, Fedora, Arch, Alpine, macOS, and WSL use the same tools.
- Treating missing optional tools as course failure.

## Required Proof

Submit a package inventory note with:

- distribution or operating system information,
- available shell, Git, Python, and compiler commands,
- package manager detected, if any,
- at least three version outputs,
- a note confirming no packages were installed or removed.

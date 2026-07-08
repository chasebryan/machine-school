# Linux Foundations Setup

## Goal

Prepare a safe working environment for Linux Foundations without making destructive changes to the machine.

## Supported environments

Use one of:

- a Linux laptop or desktop account you control,
- a Linux virtual machine,
- Windows Subsystem for Linux,
- a remote Linux shell provided for learning,
- macOS for early terminal practice, with notes where commands differ.

If you are unsure, use a virtual machine or a disposable learner account.

## Required tools

Check the basics:

```bash
uname -a
whoami
pwd
command -v sh
command -v git
command -v python3
```

Optional tools that help:

```bash
command -v bash
command -v tree
command -v shellcheck
```

Do not install packages during this setup unless you understand your package manager and have permission to modify the machine.

## Working directory

Create one learner-owned directory:

```bash
mkdir -p "$HOME/machine-school/linux-foundations"
cd "$HOME/machine-school/linux-foundations"
pwd
```

Use this directory for lesson experiments and lab artifacts.

## Proof directory

Create a place for reports:

```bash
mkdir -p proofs transcripts scripts data
```

Suggested layout:

```text
linux-foundations/
  data/
  proofs/
  scripts/
  transcripts/
```

## Safety boundary

- Do not run commands copied from the internet unless you can explain them.
- Do not use `sudo` for this course.
- Do not run recursive permission changes against `$HOME`, `/`, `/etc`, `/usr`, or project repositories.
- Do not publish raw environment output if it contains tokens, passwords, cookies, or keys.
- Do not delete files outside the course directory.

## Required setup proof

Create `proofs/setup.md` with:

- operating system and shell,
- working directory path,
- command outputs for the required tool checks,
- any missing tools,
- any differences from the course instructions,
- one paragraph explaining how you will keep labs isolated.

# Lab 6: Package Inventory

## Task

Create a read-only inventory of available development tools and package-manager context.

## Safety Boundary

Do not install, update, remove, or upgrade packages. Only run detection, version, and list commands.

## Required Artifact

Create:

```text
proofs/06-package-inventory.md
```

## Reproduction Steps

```bash
cd "$HOME/machine-school/linux-foundations"
uname -a
cat /etc/os-release 2>/dev/null || true
command -v sh
command -v bash
command -v git
command -v python3
command -v cc
command -v gcc
command -v clang
git --version 2>/dev/null || true
python3 --version 2>/dev/null || true
cc --version 2>/dev/null | head -n 1 || true
command -v dpkg-query
command -v rpm
command -v pacman
command -v apk
command -v brew
```

If a package database tool exists, run only the matching read-only command:

```bash
dpkg-query -W -f='${binary:Package}\n' 2>/dev/null | head
rpm -qa 2>/dev/null | head
pacman -Q 2>/dev/null | head
apk info 2>/dev/null | head
brew list --versions 2>/dev/null | head
```

## Proof Report Requirements

- Operating system or distribution evidence.
- Available shell, Git, Python, and compiler commands.
- Version output for at least three tools.
- Detected package manager, if any.
- A short read-only package sample, if available.
- Statement confirming no package state was changed.

## Dimension Rewards

- Linux and Operating Systems: 3
- Toolmaking and Automation: 1
- Research and Technical Writing: 1

## Review Checklist

- No install, upgrade, remove, or update commands are included.
- Missing tools are reported honestly.
- Command output is enough for another person to understand the environment.
- The learner distinguishes command availability from package installation.

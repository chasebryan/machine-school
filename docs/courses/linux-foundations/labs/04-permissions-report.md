# Lab 4: Permissions Report

## Task

Create files with different permissions and explain what changed.

## Safety Boundary

Run `chmod` only on files under `$HOME/machine-school/linux-foundations/data/permissions-lab`. Do not use `sudo`, `chown`, or recursive permission changes.

## Required Artifact

Create:

```text
proofs/04-permissions-report.md
```

## Reproduction Steps

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p data/permissions-lab
printf 'permission lab\n' > data/permissions-lab/report.txt
ls -l data/permissions-lab/report.txt
stat data/permissions-lab/report.txt
umask
chmod u=rw,g=,o= data/permissions-lab/report.txt
ls -l data/permissions-lab/report.txt
chmod u=rw,g=r,o= data/permissions-lab/report.txt
ls -l data/permissions-lab/report.txt
mkdir -p data/permissions-lab/private-dir
chmod u=rwx,g=,o= data/permissions-lab/private-dir
ls -ld data/permissions-lab/private-dir
```

## Proof Report Requirements

- Initial file permissions.
- Changed file permissions.
- Private directory permissions.
- `umask` output.
- Explanation of read, write, and execute for files.
- Explanation of read, write, and execute for directories.
- Safety note confirming no system paths were changed.

## Dimension Rewards

- Linux and Operating Systems: 4
- Research and Technical Writing: 1

## Review Checklist

- Permission examples are from the lab directory.
- The report distinguishes file execute from directory execute.
- No recursive `chmod` is used.
- No privileged commands are used.

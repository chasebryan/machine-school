# Lesson 4: Permissions and Ownership

## Goal

Inspect and explain Linux file permissions without changing system files.

## Key Concepts

- Permissions are expressed for user, group, and other.
- Read, write, and execute mean different things for files and directories.
- Ownership and group membership affect access.
- `umask` influences default permissions for newly created files.
- Permission experiments belong in a lab directory, not in system paths.

## Commands To Try

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p data/permissions
printf 'private note\n' > data/permissions/private.txt
ls -l data/permissions/private.txt
stat data/permissions/private.txt
umask
id
chmod u=rw,g=,o= data/permissions/private.txt
ls -l data/permissions/private.txt
chmod u=rw,g=r,o= data/permissions/private.txt
ls -l data/permissions/private.txt
mkdir -p data/permissions/run-demo
chmod u=rwx,g=rx,o= data/permissions/run-demo
ls -ld data/permissions/run-demo
```

## Expected Observations

- `ls -l` shows permission bits in compact form.
- `stat` gives more complete metadata.
- Removing group and other permissions from a file makes it private to the owner.
- Directories need execute permission to be entered or traversed.
- `chmod` changes permissions only on the target path unless recursive flags are used.

## Common Mistakes

- Using recursive `chmod` without understanding the target tree.
- Trying to use `chown` without permission or a reason.
- Assuming execute permission on a text file is required to read it.
- Forgetting that directory execute permission controls traversal.

## Required Proof

Submit a permissions report with:

- before and after `ls -l` output for a file,
- one `stat` excerpt,
- your `umask`,
- an explanation of read, write, and execute for directories,
- a note confirming all changes were confined to the course directory.

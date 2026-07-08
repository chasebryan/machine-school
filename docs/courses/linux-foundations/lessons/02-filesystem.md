# Lesson 2: Files and Directories

## Goal

Navigate, create, inspect, copy, move, and describe files inside a safe learner-owned directory.

## Key Concepts

- Files live in directories arranged as a tree.
- Absolute paths start at `/`; relative paths start at the current directory.
- `.` means the current directory and `..` means the parent directory.
- File names are bytes interpreted by tools; spaces and special characters require careful quoting.
- Metadata tells you size, type, time, ownership, and permissions.

## Commands To Try

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p data/filesystem-demo/notes
pwd
ls
ls -la
touch data/filesystem-demo/notes/first-note.txt
printf 'first note\n' > data/filesystem-demo/notes/first-note.txt
cp data/filesystem-demo/notes/first-note.txt data/filesystem-demo/notes/copy.txt
mv data/filesystem-demo/notes/copy.txt data/filesystem-demo/notes/renamed-copy.txt
find data/filesystem-demo -maxdepth 3 -type f | sort
stat data/filesystem-demo/notes/first-note.txt
file data/filesystem-demo/notes/first-note.txt
```

If `tree` is installed:

```bash
tree data/filesystem-demo
```

## Expected Observations

- `mkdir -p` creates missing parent directories and succeeds if they already exist.
- `ls -la` shows hidden entries and metadata.
- `find` can produce a reproducible file list when sorted.
- `stat` exposes metadata that `ls` summarizes.
- `file` guesses file type from content and metadata.

## Common Mistakes

- Forgetting quotes around paths stored in variables.
- Confusing copy with move.
- Assuming file extensions prove file type.
- Running file experiments in a real project directory instead of a lab directory.

## Required Proof

Submit a filesystem map that includes:

- your lab directory path,
- a sorted `find` output,
- one `stat` excerpt,
- one explanation of absolute versus relative path usage,
- one note about how you avoided touching files outside the lab directory.

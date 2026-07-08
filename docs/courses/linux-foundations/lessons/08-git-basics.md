# Lesson 8: Git Basics

## Goal

Use Git locally to record proof artifacts without depending on a remote service.

## Key Concepts

- A repository stores history in `.git`.
- The working tree contains editable files.
- The staging area selects what goes into the next commit.
- Commits should describe one coherent change.
- A remote is optional for local Git practice.

## Commands To Try

Create a local practice repository:

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p data/git-practice
cd data/git-practice
git init
git config user.name "Machine School Learner"
git config user.email "learner@example.invalid"
printf '# Git practice\n' > README.md
git status
git add README.md
git commit -m "Add practice readme"
git log --oneline
```

Make a second change:

```bash
printf '\nThis repository stores local practice artifacts.\n' >> README.md
git diff
git status
git add README.md
git commit -m "Describe practice repository"
git log --oneline
```

## Expected Observations

- `git status` changes after editing, staging, and committing.
- `git diff` shows unstaged content changes.
- `git log --oneline` shows commit history.
- Local config avoids changing global Git identity.
- No network or GitHub account is required for this lesson.

## Common Mistakes

- Running Git practice inside the main Machine School repository by accident.
- Using `git add .` without checking what changed.
- Committing generated files or secrets.
- Assuming a commit is the same thing as a backup on another machine.

## Required Proof

Submit a Git basics proof with:

- `git status` before and after a commit,
- `git log --oneline` showing at least two commits,
- one `git diff` excerpt before staging,
- a note confirming the practice happened in a separate local repository,
- one rule you will follow before staging files.

# Lab 7: Workstation Audit Script

## Task

Write a read-only shell script that prints system, user, filesystem, process, shell, package, and environment information.

This is the Linux Foundations boss lab.

## Safety Boundary

The script must not modify the machine. It must not install packages, remove files, change permissions, edit configuration, start services, stop services, or send signals. It must redact likely secrets before printing environment variables.

## Required Artifact

Create:

```text
scripts/workstation-audit.sh
proofs/07-workstation-audit-script.md
```

## Reproduction Steps

Create the script:

```bash
cd "$HOME/machine-school/linux-foundations"
cat > scripts/workstation-audit.sh <<'SCRIPT'
#!/usr/bin/env sh
set -eu

section() {
  printf '\n== %s ==\n' "$1"
}

has() {
  command -v "$1" >/dev/null 2>&1
}

section "system"
date -u
uname -a
hostname 2>/dev/null || true
cat /etc/os-release 2>/dev/null || true

section "user"
whoami
id
printf 'home=%s\n' "$HOME"
printf 'pwd=%s\n' "$(pwd)"

section "filesystem"
df -h . 2>/dev/null || true
mount 2>/dev/null | head -n 20 || true
find . -maxdepth 2 -type f 2>/dev/null | sort | head -n 30 || true

section "processes"
ps -p "$$" -o pid,ppid,user,stat,comm,args 2>/dev/null || true
ps -u "$(whoami)" -o pid,ppid,stat,comm,args 2>/dev/null | head -n 30 || true

section "shell"
printf 'SHELL=%s\n' "${SHELL:-unknown}"
has sh && command -v sh
has bash && bash --version 2>/dev/null | head -n 1 || true
has zsh && zsh --version 2>/dev/null || true

section "packages"
has git && git --version || true
has python3 && python3 --version || true
has cc && cc --version 2>/dev/null | head -n 1 || true
has dpkg-query && dpkg-query -W -f='${binary:Package}\n' 2>/dev/null | head -n 20 || true
has rpm && rpm -qa 2>/dev/null | head -n 20 || true
has pacman && pacman -Q 2>/dev/null | head -n 20 || true
has apk && apk info 2>/dev/null | head -n 20 || true
has brew && brew list --versions 2>/dev/null | head -n 20 || true

section "environment"
env | sort | awk '{
  lower = tolower($0)
  if (lower ~ /token|password|secret|cookie|credential|apikey|api_key|private/) {
    split($0, parts, "=")
    print parts[1] "=[redacted]"
  } else {
    print
  }
}' | head -n 80
SCRIPT
chmod u+x scripts/workstation-audit.sh
```

Run it and capture output:

```bash
scripts/workstation-audit.sh > transcripts/workstation-audit.txt
head -n 80 transcripts/workstation-audit.txt
```

## Proof Report Requirements

- Script source.
- Command used to run the script.
- Output excerpt from every section.
- Explanation of how the script stays read-only.
- Explanation of environment redaction.
- List of any commands that were missing on your machine.
- One improvement you would make in a second version.

## Dimension Rewards

- Linux and Operating Systems: 8
- Toolmaking and Automation: 5
- Research and Technical Writing: 3

## Review Checklist

- The script has system, user, filesystem, process, shell, package, and environment sections.
- The script does not use `sudo`.
- The script does not modify files except the learner-created transcript.
- The environment section redacts likely secrets.
- Package commands are read-only.
- The proof report includes enough output to show the script ran.

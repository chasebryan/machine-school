# Lab 5: Process Inspection

## Task

Inspect your shell process, start a harmless background process, document it, and stop it.

## Safety Boundary

Only stop the background `sleep` process you start for this lab. Do not signal system processes, other users' processes, services, editors, terminals, or package managers.

## Required Artifact

Create:

```text
proofs/05-process-inspection.md
```

## Reproduction Steps

```bash
cd "$HOME/machine-school/linux-foundations"
printf 'shell pid: %s\n' "$$"
ps -p "$$" -o pid,ppid,user,stat,comm,args
sleep 300 &
printf 'sleep pid: %s\n' "$!"
ps -p "$!" -o pid,ppid,user,stat,comm,args
kill "$!"
ps -p "$!" -o pid,ppid,user,stat,comm,args
```

Optional:

```bash
ps -u "$(whoami)" -o pid,ppid,stat,comm,args | head
jobs
```

## Proof Report Requirements

- Shell process details.
- Background process PID.
- `ps` output before stopping the process.
- Stop command used.
- Evidence that the process ended.
- Explanation of why the lab did not affect other processes.

## Dimension Rewards

- Linux and Operating Systems: 4
- Research and Technical Writing: 1

## Review Checklist

- The PID stopped is the PID the learner created.
- The report distinguishes process IDs from job numbers.
- The learner does not use broad process-killing commands.
- The final evidence shows the process is gone or no longer listed.

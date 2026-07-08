# Lesson 5: Processes and Signals

## Goal

Inspect running processes, start a harmless background process, and stop only the process you created.

## Key Concepts

- A process is a running program with a process ID.
- Parent process IDs show process relationships.
- Foreground and background jobs are shell concepts.
- Signals are notifications sent to processes.
- Process inspection should avoid interfering with other users or system services.

## Commands To Try

Inspect your shell and processes:

```bash
printf 'shell pid: %s\n' "$$"
ps -p "$$" -o pid,ppid,user,stat,comm,args
ps -u "$(whoami)" -o pid,ppid,stat,comm,args | head
```

Create and stop a harmless process:

```bash
sleep 300 &
printf 'background pid: %s\n' "$!"
ps -p "$!" -o pid,ppid,user,stat,comm,args
kill "$!"
ps -p "$!" -o pid,ppid,user,stat,comm,args
```

If your shell supports job control:

```bash
jobs
```

## Expected Observations

- `$$` is the current shell process ID.
- `$!` is the most recent background process ID.
- `ps` can show parent process, status, command name, and arguments.
- `kill` sends a signal; with no signal specified it sends the default termination signal.
- After termination, `ps -p` no longer shows the process.

## Common Mistakes

- Killing a process you did not start.
- Confusing a job number like `%1` with a process ID.
- Assuming `kill` always means immediate destruction.
- Running process experiments on shared production machines.

## Required Proof

Submit a process inspection note with:

- your shell process details,
- the background `sleep` process details,
- the command used to stop it,
- before and after evidence,
- a short explanation of why the lab is safe.

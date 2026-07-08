# Linux Foundations

**Status:** Pass 2 draft in progress

## Goal

Build enough Linux and terminal literacy to operate inside a real development environment.

## Prerequisites

None. This is a starting course.

## Course map

Start with [Setup](setup.md), then work through the lessons and labs in order.

| Module | Lesson | Lab |
| --- | --- | --- |
| 1 | [Terminal Orientation](lessons/01-terminal.md) | [Terminal Transcript](labs/01-terminal-transcript.md) |
| 2 | [Files and Directories](lessons/02-filesystem.md) | [Filesystem Map](labs/02-filesystem-map.md) |
| 3 | [Text Files and Streams](lessons/03-text-streams.md) | [Stream Pipeline](labs/03-stream-pipeline.md) |
| 4 | [Permissions and Ownership](lessons/04-permissions.md) | [Permissions Report](labs/04-permissions-report.md) |
| 5 | [Processes and Signals](lessons/05-processes.md) | [Process Inspection](labs/05-process-inspection.md) |
| 6 | [Packages and Environments](lessons/06-packages.md) | [Package Inventory](labs/06-package-inventory.md) |
| 7 | [Shell Scripting](lessons/07-shell-scripting.md) | [Workstation Audit Script](labs/07-workstation-audit-script.md) |
| 8 | [Git Basics](lessons/08-git-basics.md) | Capstone preparation |

## Required proofs

- Create a reproducible development environment note.
- Navigate, inspect, and transform files from the command line.
- Explain permissions with examples.
- Record and explain a process inspection.
- Write a small shell script that automates a repeated task.

## Dimension rewards

Linux and Operating Systems, Toolmaking and Automation, Research and Technical Writing.

## Boss lab

Build a command-line workstation audit script that prints useful system, file, process, and environment information without modifying the system.

See [Capstone](capstone.md) and [Rubric](rubric.md).

Prepare a clean beginner workstation setup guide and demonstrate it with commands, outputs, and troubleshooting notes.

## Completion standard

The course is complete when the learner can link to every required proof and explain the capstone without relying on hidden steps.

## Safety standard

Course commands must be run in a learner-owned directory unless the lesson explicitly says a command is read-only. Do not use `sudo`, do not change system package state, and do not publish secrets from environment variables or configuration files.

# C Foundations Capstone

## Capstone Direction

Build a documented C command-line tool with tests, a short manual, and failure-mode notes.

This is a future full-course capstone. It is not a degree, certificate of academic credit, or professional credential.

## Candidate Tool

Build a small local file scanner that reports:

- file size,
- byte frequency summary,
- printable string excerpts from a learner-created sample,
- simple format clues with uncertainty clearly stated,
- error messages for missing or unreadable files.

## Safety Boundary

- Read only files supplied as command-line arguments.
- Use benign learner-created samples.
- Do not scan private directories, credentials, devices, or other users' files.
- Do not include exploit guidance or offensive instructions.

## Required Artifacts

- source code,
- build command or `Makefile`,
- test inputs,
- expected outputs,
- manual page or usage note,
- proof report,
- limitation notes.

## Completion Standard

The capstone is complete when the tool compiles cleanly, handles expected errors, runs on benign local samples, and can be reproduced by another learner from the report.

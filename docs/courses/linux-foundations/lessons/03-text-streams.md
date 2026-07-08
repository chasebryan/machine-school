# Lesson 3: Text Files and Streams

## Goal

Read, filter, transform, count, and combine text streams using small commands.

## Key Concepts

- Standard input feeds a program.
- Standard output carries normal results.
- Pipes connect one program's output to another program's input.
- Filters do one small text operation well.
- Reproducible pipelines should use explicit input files and predictable sorting.

## Commands To Try

Create a small data file:

```bash
cd "$HOME/machine-school/linux-foundations"
mkdir -p data/streams
printf 'user,course,status\nada,linux,started\nken,c,planned\nada,c,planned\nlinus,linux,started\n' > data/streams/learners.csv
```

Inspect and transform it:

```bash
cat data/streams/learners.csv
head -n 2 data/streams/learners.csv
tail -n 2 data/streams/learners.csv
wc -l data/streams/learners.csv
grep 'linux' data/streams/learners.csv
cut -d ',' -f 1 data/streams/learners.csv
cut -d ',' -f 1 data/streams/learners.csv | sort | uniq -c
grep 'started' data/streams/learners.csv | cut -d ',' -f 1,2 | sort
```

Save a pipeline result:

```bash
grep 'started' data/streams/learners.csv | sort > data/streams/started.csv
cat data/streams/started.csv
```

## Expected Observations

- `cat` prints the whole file; `head` and `tail` limit output.
- `wc -l` counts newline-terminated lines.
- `grep` selects matching lines.
- `cut` splits simple delimited text.
- `sort | uniq -c` counts adjacent equal lines, so sorting first matters.

## Common Mistakes

- Treating CSV as simple text when fields may contain commas or quotes.
- Forgetting that `uniq` only combines adjacent duplicates.
- Overwriting an input file with output from the same pipeline.
- Losing the command history needed to reproduce a result.

## Required Proof

Submit a stream pipeline report with:

- input file contents,
- at least three pipeline commands,
- the output from each pipeline,
- one explanation of why command order matters,
- one limitation of plain text processing.

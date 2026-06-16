# Task Briefs

## Purpose

This folder contains normalized task briefs extracted from the original course materials and homework files.

Task briefs are used by Codex and subagents to understand what must be implemented without repeatedly parsing raw PDFs or DOCX files.

## Source folders

Original task sources are stored in:

```text
resources/course_materials/
resources/course_homeworks/
```

Do not edit the original course files.

Create clean task briefs here instead.

## Expected task-brief files

Recommended files:

```text
classwork1.md
controlflow.md
classwork4.md
classwork5.md
classwork8.md
classwork9.md
classwork10.md
loops-and-conditionals-exercises.md
functions-exercises.md
classes-with-logic-exercises.md
```

## Task brief format

Each task brief should use this format:

```text
# Task Brief: <source name>

## Source

Original file:

## Topic

Main topic:

## Required filename

Required filename, if explicitly stated:

## Tasks

### Task 1

Original requirement:

Expected input:

Expected output:

Implementation notes:

Testing notes:

### Task 2

Original requirement:

Expected input:

Expected output:

Implementation notes:

Testing notes:
```

## Rules

When creating task briefs:

* preserve the original task meaning;
* preserve required filenames;
* preserve required class names, function names, method names, and attributes;
* preserve example inputs and outputs;
* translate Bulgarian only when needed for implementation clarity;
* do not invent missing requirements;
* mark unclear requirements as ambiguous;
* keep implementation notes short;
* include testing notes for non-trivial tasks.

## Implementation guidance

Codex should use task briefs as the primary implementation reference after the original course files.

Preferred workflow:

```text
original course file -> task brief -> implementation -> tests -> review
```

Do not implement directly from memory.

Always verify the task brief against the original source when behavior is unclear.

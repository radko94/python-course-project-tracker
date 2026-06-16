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

Create the DOCX-derived task briefs first, then the exercise-PDF briefs:

```text
1. classwork1.md
2. controlflow.md
3. classwork4.md
4. classwork5.md
5. classwork8.md
6. classwork9.md
7. classwork10.md
8. loops-and-conditionals-exercises.md
9. functions-exercises.md
10. classes-with-logic-exercises.md
```

Use lecture, handout, syllabus, and grading PDFs as supporting context.
Use `PythonNotesForProfessionals.pdf` only as fallback reference material.

## Task brief format

Each task brief should use this format:

```text
# Task Brief: <source name>

## Source

Original file:

Original task/page:

Verification status:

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
* cite the original file and task number/page when possible;
* record whether the brief was verified against the original PDF/DOCX.

## Extraction notes

Text extracted from PDF and DOCX files can lose formatting.

Verify against the original resource when a task contains:

```text
powers or superscripts
fractions
formulas
tables
screenshots
console shapes
spacing-sensitive output
unclear Bulgarian wording
```

Do not rename original resource files, even when their filenames contain
spelling mistakes. Use the filename that exists in `resources/`.

## Implementation guidance

Codex should use task briefs as the primary implementation reference after the original course files.

Preferred workflow:

```text
original course file -> task brief -> implementation -> tests -> review
```

Do not implement directly from memory.

Always verify the task brief against the original source when behavior is unclear.

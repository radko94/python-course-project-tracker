# Solved Examples

## Purpose

This folder contains verified solved examples from the Python Programming course.

Solved examples are used for:

* reference implementations;
* exam preparation;
* checking task-solving style;
* comparing alternative solutions;
* validating expected behavior;
* building tests from known correct outputs.

## Source folders

Use these folders as the source of truth:

```text
resources/course_materials/
resources/course_homeworks/
tasks/task-briefs/
```

Do not edit the original course files.

## Recommended files

Use this folder for:

```text
classwork1-solutions.md
controlflow-solutions.md
classwork4-solutions.md
classwork5-solutions.md
classwork8-solutions.md
classwork9-solutions.md
classwork10-solutions.md
loops-and-conditionals-solutions.md
functions-solutions.md
classes-with-logic-solutions.md
```

## Solved example format

Use this format:

```text
# Solved Example: <task name>

## Source

Original file:

Task number:

## Task summary

## Solution code

## Explanation

## Expected input

## Expected output

## Edge cases

## Related tests

## Notes
```

## Rules

When adding solved examples:

* preserve the original task requirement;
* preserve required filenames when explicitly stated;
* preserve expected input and output examples;
* keep code readable;
* prefer simple course-compatible Python;
* avoid unnecessary design patterns;
* avoid unnecessary dependencies;
* include edge cases where useful;
* link related tests when available;
* mark unverified solutions clearly.

## Verification status

Use one of these statuses:

```text
Verified:
  The solution was implemented and tests passed.

Partially verified:
  The solution was reviewed, but not fully tested.

Unverified:
  The solution is a draft or example only.
```

## Testing link

Every non-trivial solved example should reference related tests:

```text
Related tests:
- tests/unit/test_<module>.py
- tests/integration/test_<module>.py
```

## Final rule

Solved examples must be correct, simple, and useful for revision.

Do not store random drafts here.

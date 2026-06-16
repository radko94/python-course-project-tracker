# Code Review

## Purpose

This file defines the review checklist for this Python course project.

Use this checklist before finalizing any code, tests, documentation, or project-structure change.

The goal is to catch:

* incorrect behavior;
* missing course requirements;
* weak tests;
* bad Python style;
* unnecessary complexity;
* unsafe file handling;
* unexplainable design decisions.

## Review order

Review every change in this order:

```text id="078e10"
1. Task requirement match
2. Course compatibility
3. Functional correctness
4. Test coverage
5. Code quality
6. Type hints and docstrings
7. Design-pattern usage
8. File and path safety
9. Console behavior
10. Random behavior
11. Date and time behavior
12. Dependencies
13. Validation commands
14. Documentation review
15. Final diff review
16. Final report format
```

## 1. Task requirement match

Check:

```text id="2xq9fd"
Does the implementation solve the requested task?
Does it preserve required inputs?
Does it preserve required outputs?
Does it preserve required filenames?
Does it follow examples from the task statement?
Does it avoid inventing extra behavior?
Does it avoid silently changing requirements?
```

If the task statement is in Bulgarian, confirm that the meaning was preserved correctly.

## 2. Course compatibility

Check:

```text id="7znqrh"
Is the solution suitable for a Python Programming university course?
Is the code readable enough for defense?
Is the logic understandable by a student?
Does it match the course topics?
Does it avoid unnecessary advanced abstractions?
Does it preserve direct homework submission requirements when required?
```

Course requirements override generic architecture preferences.

## 3. Functional correctness

Check:

```text id="mtx66l"
normal cases
edge cases
invalid input where required
empty input where relevant
boundary values
state changes
return values
printed output
generated files
```

For mathematical tasks, check formulas carefully.

For list/string tasks, check indexing and slicing boundaries.

For date/time tasks, check month/day boundaries.

For games, check win/loss logic and attempt limits.

## 4. Test coverage

Check:

```text id="6qlfux"
Are there tests for new non-trivial logic?
Are course examples tested?
Are edge cases tested?
Are invalid inputs tested when required?
Are file outputs tested?
Are state changes tested?
Are random behaviors controlled?
Are console wrappers tested when necessary?
Was coverage measured for Python implementation work?
Is total implemented-code coverage at least 80%, or is the shortfall explained?
```

Preferred tools:

```text id="uu6wxm"
pytest
pytest.mark.parametrize
tmp_path
monkeypatch
capsys
fixtures
coverage.py
```

Do not accept untested non-trivial logic.

## 5. Code quality

Check:

```text id="pvk7sa"
clear names
small functions
single responsibility
simple control flow
no duplicated logic
no unused imports
no dead code
no large dense blocks
no unnecessary globals
no hidden side effects
```

Preferred style:

```text id="8iqg3p"
pure function -> unit test -> thin console wrapper
```

Avoid:

```text id="4qhxfd"
giant scripts
deep nesting
magic numbers without explanation
unnecessary classes
unnecessary inheritance
unnecessary dependencies
complex code for beginner tasks
```

## 6. Type hints and docstrings

Check:

```text id="jyteyu"
Are public functions typed?
Are return types clear?
Are complex functions documented?
Are classes documented when useful?
Are comments meaningful?
```

Do not add useless comments that repeat obvious code.

## 7. Design-pattern usage

If a design pattern is used, check:

```text id="qdtf40"
Is the pattern necessary?
Does it solve a real project problem?
Is simple code insufficient?
Is the pattern Pythonic?
Is the implementation small?
Can it be explained during defense?
Is it tested?
Is it documented?
Was a simpler function, collection, or class considered first?
Does the pattern solve a problem from this codebase rather than a generic pattern exercise?
```

Reject patterns used only to make the project look advanced.

Required documentation format:

```text id="gk3zt6"
Pattern:
Location:
Problem solved:
Why simple code was not enough:
How it is tailored to this project:
How it is tested:
```

## 8. File and path safety

For file tasks, check:

```text id="49g0un"
Uses pathlib.Path
Avoids absolute paths
Accepts paths as arguments where possible
Uses UTF-8 encoding unless specified otherwise
Does not overwrite unrelated files
Creates expected output files
Tests file contents
Uses tmp_path in tests
```

Do not allow hardcoded local machine paths.

## 9. Console behavior

For console tasks, check:

```text id="soufli"
input() is kept in wrapper functions
print() output matches expected examples
business logic is testable separately
input loops terminate correctly
sentinel values are handled correctly
invalid input is handled as required
```

Do not bury complex logic directly inside `input()` loops.

## 10. Random behavior

For random-based tasks, check:

```text id="b9aqqe"
random generation is isolated
tests can use deterministic values
game logic is separate from console input
attempt limits are enforced
win/loss behavior is tested
```

Do not accept tests that depend on unpredictable randomness.

## 11. Date and time behavior

For date/time tasks, check:

```text id="trvykg"
date calculations are deterministic
current time is isolated when needed
month/day logic is correct
boundary dates are tested
course simplifications are preserved
```

If the task says one month equals 30 days, preserve that simplification.

## 12. Dependencies

Check:

```text id="h7la5h"
Was a new dependency added?
Is it necessary?
Could the standard library solve the problem?
Was official documentation checked?
Is it configured in pyproject.toml?
Is it used in tests?
```

Do not add dependencies without justification.

## 13. Validation commands

Run relevant commands before finalizing.

Full validation:

```bash id="s3s6ok"
python -m pytest
python -m coverage run -m pytest
python -m coverage report
python -m coverage report --fail-under=80
python -m ruff check .
python -m ruff format --check .
python -m mypy src
```

Fast validation:

```bash id="903ip5"
python -m pytest tests/unit
python -m pytest tests/integration
python -m ruff check .
```

If a command fails:

```text id="rybw8j"
fix the issue
or clearly report the failure
or explain why the command is not applicable yet
```

## 14. Documentation review

Check:

```text id="tkgex8"
README stays accurate
docs stay aligned with code
task briefs match implemented behavior
implemented homework has a task README
homework README explains source, behavior, assumptions, and test command
design patterns are documented when used
new commands are documented if needed
course requirements are not contradicted
```

Do not let documentation become more advanced than the actual project.

## 15. Final diff review

Before final response, inspect the final diff.

Check:

```text id="7u7iq7"
No unrelated changes
No accidental file deletion
No accidental folder rename
No generated junk files
No broken imports
No debug print leftovers
No TODOs unless intentionally documented
No secrets or local paths
```

## 16. Final report format

Use this final response format:

```text id="2mgevh"
Changed:
- path/to/file.py
- path/to/test_file.py

Tested:
- python -m pytest

Notes:
- short note if needed
```

Keep final reports short.

Do not include long explanations unless explicitly requested.

## Hard rejection checklist

Reject or fix the change if it has:

```text id="w6wzwl"
incorrect task behavior
missing required filename
missing expected output
untested non-trivial logic
missing unit tests for changed Python logic
coverage below 80% without explanation
uncontrolled randomness
hardcoded absolute paths
unnecessary design patterns
unnecessary dependencies
large unrelated rewrites
course-incompatible complexity
failing relevant tests
```

## Final rule

A change is complete only when it is:

```text id="f9dt60"
correct
course-compatible
readable
tested
validated
reviewed
explainable
```

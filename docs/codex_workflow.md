# Codex Workflow

## Purpose

This file defines how Codex must work in this repository.

The goal is to produce correct, testable, readable Python code that matches the university course materials and remains suitable for course project defense.

Codex must not start coding before understanding the task, files, requirements, and expected validation.

## Default workflow

For every task, follow this workflow:

```text
1. Inspect
2. Understand
3. Research when needed
4. Plan
5. Delegate to subagents when useful
6. Implement
7. Test
8. Review
9. Report
```

## 1. Inspect

Before making changes, inspect:

```text
AGENTS.md
docs/course-context.md
docs/codex_workflow.md
docs/coding_standards.md
docs/testing-strategy.md
docs/design-patterns.md
docs/code-review.md
resources/course_materials/
resources/course_homeworks/
tasks/task-briefs/
tasks/solved-examples/
tasks/exam-prep/
src/
tests/
pyproject.toml
README.md
```

Inspect only the files relevant to the current task unless the task requires broader project understanding.

## 2. Understand

Before coding, identify:

```text
task source
task topic
expected input
expected output
required filename
required behavior
course constraints
existing related code
existing related tests
```

Do not invent missing requirements.

If the task is ambiguous, choose the simplest course-compatible interpretation and document the assumption.

## 3. Research when needed

Use online research when:

```text
using unfamiliar Python APIs
adding dependencies
configuring tools
changing project architecture
using design patterns
working with pytest, coverage, Ruff, mypy, matplotlib, Pillow, CSV, pathlib, datetime, random, sys, os
validating latest Python documentation
```

Prefer official documentation.

Priority:

```text
1. Python documentation
2. pytest documentation
3. coverage.py documentation
4. Ruff documentation
5. mypy documentation
6. official dependency documentation
7. high-quality educational sources only when official docs are not enough
```

Do not use random blog posts as the main source of truth.

Do not research for trivial syntax or obvious local edits.

## 4. Plan

Before implementation, prepare a short plan.

The plan must include:

```text
files to read
files to change
tests to add or update
validation commands to run
possible risks
```

Keep the plan short and practical.

Do not over-plan small tasks.

## 5. Subagent usage

Use subagents for larger work.

Recommended roles:

```text
explorer:
  Reads project files, course materials, task briefs, and existing code.
  Does not edit code.

docs-researcher:
  Checks official documentation and validates APIs, tools, patterns, dependencies, and best practices.
  Does not edit code.

implementer:
  Writes or updates production code.
  Must follow task requirements and project rules.

tester:
  Writes and runs tests.
  Verifies normal cases, edge cases, invalid input, and course examples.

reviewer:
  Reviews correctness, simplicity, course compatibility, test coverage, and maintainability.
```

Use subagents when:

```text
the task spans multiple files
the task requires course-material analysis
the task needs online documentation validation
the task needs new tests
the task uses design patterns
the task changes architecture
the task is risky
```

Do not use subagents for very small edits.

Do not let multiple agents edit the same file at the same time.

## 6. Implementation rules

When implementing code:

```text
prefer pure functions
keep console I/O separate from logic
write thin console wrappers
preserve required filenames when explicitly stated
preserve expected output when examples are given
use simple readable Python
use type hints for public functions
use pathlib for file paths
avoid global mutable state
avoid unnecessary classes
avoid unnecessary dependencies
avoid unnecessary design patterns
```

When implementing a homework/classwork task, add a task README. Prefer:

```text
src/homeworks/<task_slug>/README.md
```

If the implementation must preserve a direct-submission filename, keep that
wrapper compatible and still document the task in the nearest implementation
README.

The README should state:

```text
original source file and task number
what the code solves
expected input and output
assumptions or ambiguities
how to run tests
```

Preferred structure:

```text
src/
  package_or_module/
    logic.py
    cli.py

tests/
  unit/
  integration/
```

Preferred task style:

```text
course task -> pure function -> unit test -> optional console wrapper
```

## 7. Course compatibility

The course materials are the source of truth for behavior.

Raw files in `resources/course_materials/` and
`resources/course_homeworks/` override task briefs, solved examples,
exam-prep notes, and docs if there is a conflict.

When solving classwork/homework:

```text
follow the Bulgarian task statement
keep required inputs and outputs
keep required file names when stated
use beginner-readable Python
do not replace simple course logic with advanced abstractions
do not ignore examples
do not silently change behavior
```

If a homework explicitly says all code must be in one file, preserve that requirement for direct homework submission.

For the structured project version, reusable logic may still be extracted into modules if the submission wrapper remains compatible.

## 7a. Resource extraction workflow

Before implementing from raw course material, normalize the task when useful:

```text
original resource -> normalized task brief -> implementation -> tests -> review
```

For DOCX/PDF extraction:

```text
preserve Bulgarian meaning
preserve exact required filenames
preserve examples and expected output
record unclear formulas or formatting as ambiguous
cite the original file and task/page when possible
verify formulas, screenshots, powers, fractions, and layout-sensitive output against the original
```

Do not rename original resource files, even when filenames contain spelling
mistakes. Match the filenames that exist on disk.

## 8. Testing workflow

For every non-trivial change:

```text
add or update unit tests
add integration tests for file I/O or console flows when needed
measure coverage for Python implementation work
run relevant tests
run linting when available
run type checking when available
```

Use:

```bash
python -m pytest
python -m pytest tests/unit
python -m pytest tests/integration
python -m coverage run -m pytest
python -m coverage report
python -m coverage report --fail-under=80
python -m ruff check .
python -m ruff format --check .
python -m mypy src
```

Use only the commands relevant to the current change.

If a command fails, fix the issue or clearly report the failure.

Python implementation work should reach at least 80% total coverage. If it
does not, report why the remaining lines are not covered.

## 9. Test design rules

Tests should cover:

```text
course examples
normal input
edge cases
invalid input
empty input where relevant
boundary values
file creation
file content
printed output
random behavior through controlled seeds or mocks
```

Use:

```text
pytest.mark.parametrize
tmp_path
monkeypatch
capsys
fixtures
```

Do not test implementation details when behavior tests are enough.

## 10. Design-pattern workflow

Before using a design pattern:

```text
identify the real problem
research the pattern if needed
compare with simpler code
apply the smallest useful version
document why it is used
add tests
```

Do not use design patterns only to make the project look advanced.

Every pattern must be explainable during course defense.

Prefer simple Python data structures and functions before patterns. Use a
pattern only when it removes real duplication, separates storage from logic,
isolates menu actions, adapts an awkward interface, or simplifies a multi-step
workflow.

## 11. File I/O workflow

For file tasks:

```text
use pathlib.Path
avoid hardcoded absolute paths
accept paths as function arguments
keep input files separate from output files
test with tmp_path
verify generated file contents
```

Do not write tests that depend on files outside the test fixture area unless explicitly required.

## 12. Randomness workflow

For random-based tasks and games:

```text
isolate random generation
allow deterministic testing
use dependency injection where simple
test game logic separately from console input
```

Do not make tests depend on unpredictable random output.

## 13. Console workflow

For input/output tasks:

```text
keep input() and print() in wrapper functions
test business logic separately
use monkeypatch for input tests
use capsys for printed output tests
```

Do not mix complex business logic directly inside input loops when it can be extracted.

## 14. Review workflow

Before final response, review:

```text
task requirement match
course compatibility
code readability
unnecessary complexity
missing tests
failing tests
bad names
duplicated logic
unsafe file paths
uncontrolled randomness
incorrect output formatting
```

Use `docs/code-review.md` as the detailed checklist.

## 15. Reporting workflow

Final reports must be short.

Use this format:

```text
Changed:
- path/to/file.py
- path/to/test_file.py

Tested:
- python -m pytest

Notes:
- short note if needed
```

Do not include long explanations unless explicitly requested.

## Hard rules

Do not:

```text
start coding before reading the relevant task
ignore course materials
delete course resources
rename folders without permission
add dependencies without justification
overengineer beginner tasks
skip tests for non-trivial logic
hide logic in console input loops
use design patterns without need
change expected outputs silently
make broad rewrites for small tasks
```

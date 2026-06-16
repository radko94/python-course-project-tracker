# AGENTS.md

## Project identity

This repository is a Python Programming university course project.

The project must support:

* course homework and classwork task solving;
* exam preparation;
* final course project implementation;
* unit and integration testing;
* clean Python structure;
* readable code suitable for university defense;
* professional practices without unnecessary overengineering.

The project must stay compatible with the actual course materials stored in this repository.

## Source of truth

Before implementing or modifying code, inspect the relevant files in this order:

1. `AGENTS.md`
2. `docs/course-context.md`
3. `docs/codex_workflow.md`
4. `docs/coding_standards.md`
5. `docs/testing-strategy.md`
6. `docs/design-patterns.md`
7. `docs/code-review.md`
8. `resources/course_materials/`
9. `resources/course_homeworks/`
10. `tasks/task-briefs/`
11. `tasks/solved-examples/`
12. `tasks/exam-prep/`

Do not ignore course requirements in favor of generic Python style.

## Project structure

Use the existing structure:

```text
PYTHON_COURSE_PROJECT/
  .codex/
    agents/
      docs-researcher.toml
      explorer.toml
      implementer.toml
      reviewer.toml
      tester.toml
    config.toml

  docs/
    code-review.md
    codex_workflow.md
    coding_standards.md
    course-context.md
    design-patterns.md
    testing-strategy.md

  resources/
    course_homeworks/
    course_materials/

  src/

  tasks/
    exam-prep/
    solved-examples/
    task-briefs/

  tests/
    integration/
    unit/

  .gitignore
  AGENTS.md
  pyproject.toml
  README.md
```

Do not reorganize folders unless explicitly requested.

## Mandatory workflow

For every task:

1. Read the relevant task statement.
2. Identify the expected course topic.
3. Check existing code before writing new code.
4. Prefer simple, readable implementation.
5. Extract reusable logic into pure functions.
6. Keep console input/output in thin wrappers.
7. Add or update tests.
8. Run validation commands.
9. Review the final diff.
10. Report only what changed, what was tested, and what remains.

## Python implementation rules

Follow these rules:

* Use modern Python 3.
* Prefer simple functions over unnecessary classes.
* Use classes when the task requires OOP or when stateful modeling is justified.
* Keep functions small and focused.
* Use descriptive names.
* Avoid global mutable state.
* Avoid duplicated logic.
* Avoid hardcoded paths inside business logic.
* Use `pathlib.Path` for file paths.
* Use type hints for public functions.
* Use docstrings for non-trivial modules, classes, and functions.
* Keep code readable for university defense.
* Do not hide simple beginner logic behind excessive abstractions.

## Testing rules

All non-trivial logic must be testable.

Prefer:

```text
pure function -> unit test -> optional console wrapper
```

Use:

* `pytest` for tests;
* `tmp_path` for file tests;
* `monkeypatch` for input mocking;
* `capsys` for output assertions;
* parametrized tests for repeated examples;
* integration tests for file I/O, generated files, and multi-step flows.

Tests must cover:

* normal input;
* edge cases;
* invalid input where required;
* examples from the course materials;
* file operations where applicable.

## Course-material rules

Course materials are stored in:

```text
resources/course_materials/
resources/course_homeworks/
```

Task briefs are stored in:

```text
tasks/task-briefs/
```

Solved examples are stored in:

```text
tasks/solved-examples/
```

Exam preparation materials are stored in:

```text
tasks/exam-prep/
```

When implementing a course task:

* preserve the required behavior from the task statement;
* preserve required filenames when explicitly stated;
* preserve required console output when explicitly stated;
* keep Bulgarian task meaning intact when translating internally;
* do not invent requirements that are not in the task.

## Design-pattern rules

Use design patterns only when they solve a real problem.

Allowed patterns when justified:

* Strategy
* Factory Method
* Repository
* Command
* Adapter
* Facade
* Observer

For every design pattern used, document:

* why it is needed;
* where it is implemented;
* what problem it solves;
* why simpler code is not enough;
* how it is tested.

Do not add design patterns only to make the project look more advanced.

## Research rules

Use online research when:

* using unfamiliar Python APIs;
* adding dependencies;
* configuring tooling;
* changing architecture;
* applying design patterns;
* relying on framework-specific behavior;
* validating latest Python documentation.

Prefer official documentation:

* Python documentation;
* pytest documentation;
* coverage.py documentation;
* Ruff documentation;
* mypy documentation;
* library documentation for any dependency used.

Do not use random blog posts as primary authority when official documentation exists.

## Subagent rules

Use subagents when the task is large, unclear, or split across multiple files.

Recommended delegation:

```text
explorer:
  Reads project files, course materials, task briefs, and existing code.
  Does not edit code.

docs-researcher:
  Checks official documentation and validates APIs, tools, patterns, and best practices.
  Does not edit code.

implementer:
  Writes or updates production code.
  Must follow explorer and docs-researcher findings.

tester:
  Writes and runs tests.
  Must verify normal cases, edge cases, invalid input, and course examples.

reviewer:
  Reviews correctness, simplicity, course compatibility, design quality, tests, and regressions.
```

Do not let multiple agents edit the same file at the same time.

## Validation commands

Use these commands when applicable:

```bash
python -m pytest
python -m pytest tests/unit
python -m pytest tests/integration
python -m coverage run -m pytest
python -m coverage report
python -m ruff check .
python -m ruff format --check .
python -m mypy src
```

If a command fails, fix the issue or clearly report why it fails.

## Output rules

When reporting work:

* Be short.
* State changed files.
* State tests run.
* State remaining issues.
* Do not write long explanations unless requested.
* Do not include unrelated advice.

Preferred final format:

```text
Changed:
- file1
- file2

Tested:
- command

Notes:
- short note if needed
```

## Hard restrictions

Do not:

* delete course materials;
* rename existing folders without explicit permission;
* implement everything as one giant script unless required;
* overengineer beginner tasks;
* skip tests for non-trivial logic;
* silently change task requirements;
* ignore examples from the course materials;
* add dependencies without justification;
* use design patterns without documenting the reason;
* make broad rewrites when a focused change is enough.

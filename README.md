# Python Course Project

This repository supports `CS338 - Python Programming`: classwork and homework
solutions, exam preparation, and a final course project.

The project should stay course-compatible, readable, testable, and suitable for
university defense. Prefer simple Python over unnecessary architecture.

## Main Workflow

```text
original resource -> task brief -> implementation -> tests -> review
```

Before implementing a task, read the original material in `resources/` or the
normalized brief in `tasks/task-briefs/`. If they conflict, the original
resource wins.

## Folders

```text
docs/        Project rules, course context, workflow, testing, and review notes
resources/   Original course PDFs and DOCX homework/classwork files
tasks/       Normalized briefs, solved examples, and exam-prep notes
src/         Production Python code
tests/       Pytest unit and integration tests
```

Do not edit or rename original course materials under `resources/`.

## Coding Style

Preferred structure:

```text
pure function -> unit test -> thin console wrapper
```

Use simple, typed, readable Python. Keep `input()` and `print()` in small
wrappers when possible. Use `pathlib.Path` for file paths and `pytest` for
tests.

Every implemented homework/classwork task should have a short README near its
implementation explaining the original source, solved behavior, assumptions,
and test command.

Python file changes that alter executable behavior should include unit tests
for changed logic and aim for at least 80% total code coverage.

## Validation

Use the relevant commands for the current change:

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

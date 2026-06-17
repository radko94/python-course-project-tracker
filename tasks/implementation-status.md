# Implementation Status

Audit date: 2026-06-17

This file maps the course task sources to the current implementation state.
Original files in `resources/` remain the source of truth.

## Implemented Homework/Classwork Sources

| Source | Brief | Implementation | Tests | Notes |
| --- | --- | --- | --- | --- |
| `resources/course_homeworks/classwork1.docx` | `tasks/task-briefs/classwork1.md` | `src/homeworks/classwork1/` | `tests/unit/test_classwork1.py` | Implemented with one function per expression and `classwork1.py` preserved. |
| `resources/course_homeworks/controlflow.docx` | `tasks/task-briefs/controlflow.md` | `src/homeworks/controlflow/` | `tests/unit/test_controlflow.py` | Implemented as pure functions in `classwork3.py`. |
| `resources/course_homeworks/classwork4.docx` | `tasks/task-briefs/classwork4.md` | `src/homeworks/classwork4/` | `tests/unit/test_classwork4.py` | Implemented as list-processing pure functions. |
| `resources/course_homeworks/classwork5.docx` | `tasks/task-briefs/classwork5.md` | `src/homeworks/classwork5/` | `tests/unit/test_classwork5.py` | Implemented. Public course function names are preserved where required. |
| `resources/course_homeworks/classwork8.docx` | `tasks/task-briefs/classwork8.md` | `src/homeworks/classwork8/` | `tests/unit/test_classwork8.py` | Implemented with path-based file helpers and fake plotter tests. |
| `resources/course_homeworks/classwork9.docx` | `tasks/task-briefs/classwork9.md` | `src/homeworks/classwork9/` | `tests/unit/test_classwork9.py` | Implemented as deterministic date/time/game helpers. |
| `resources/course_homeworks/classwork10.docx` | `tasks/task-briefs/classwork10.md` | `src/homeworks/classwork10/` | `tests/unit/test_classwork10.py` | Implemented as string and formatting helpers. |

## Not Yet Implemented Exercise Sources

| Source | Brief | Implementation | Notes |
| --- | --- | --- | --- |
| `resources/course_materials/Loops and Conditionals Excercises.pdf` | `tasks/task-briefs/loops-and-conditionals-exercises.md` | Missing | 15 extra loop/conditional exercise tasks. |
| `resources/course_materials/Functions Exercises.pdf` | `tasks/task-briefs/functions-exercises.md` | Missing | Tasks 1-9 are visible in extracted text; tasks 10-12 need original PDF verification because extracted text omits the full requirements. |
| `resources/course_materials/Classes with logic Excercises.pdf` | `tasks/task-briefs/classes-with-logic-exercises.md` | Missing | OOP exercise sets for Library/Book, ConcertHall/Person, Account/Card, and LoginManager/User. |

## Final Course Project

| Source | Brief | Implementation | Notes |
| --- | --- | --- | --- |
| Moodle screenshot titled `Курсова задача` | `tasks/task-briefs/course-project.md` | `src/course_project/` | Console Python app with several functions; classes preferred; GUI/web optional bonus. |

## Supporting Course Materials

The remaining PDFs in `resources/course_materials/` are syllabus, lectures,
handouts, grading notes, or a secondary Python reference. They support study
and implementation decisions, but they are not currently represented as
individual implemented homework packages.

## Validation Notes

The repository now has project/tool configuration in `pyproject.toml`, but the
active system Python must have the dev tools installed before running the full
validation suite:

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m coverage run -m pytest
python -m coverage report
python -m ruff check .
python -m ruff format --check .
python -m mypy src
```

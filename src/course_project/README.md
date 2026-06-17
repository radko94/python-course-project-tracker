# Course Project: Personal Finance Tracker

## Source

Original source: Moodle screenshot titled `Курсова задача`.

Normalized brief: `tasks/task-briefs/course-project.md`

## What This Solves

This package implements a console-based personal finance tracker. It lets a
user manage categories, record income and expenses, review transactions, see a
monthly summary, and save/load data from a JSON file.

The project satisfies the visible course-project requirement:

```text
Python console application with several functions.
Classes are desirable for implementing the functionality.
GUI or web interface gives bonus points, but is optional.
```

## Main Features

- add categories with optional monthly spending limits;
- add income and expense transactions;
- list and filter transactions;
- calculate total income, total expenses, and balance;
- calculate monthly summaries by category;
- show spending-limit status for a selected month;
- persist data in a UTF-8 JSON file.

## Structure

```text
src/course_project/
  models.py    Category and Transaction classes
  tracker.py   ExpenseTracker business logic and summaries
  storage.py   JSON persistence
  cli.py       thin console interface
  __main__.py  command-line entry point
```

## Expected Input and Output

The console app reads menu choices and user-entered values:

```text
category name
optional monthly limit
transaction type: income or expense
amount
category
description
date in YYYY-MM-DD format
year and month for reports
```

It prints categories, transactions, monthly summaries, validation errors, and
save/exit messages.

## Assumptions

The screenshot does not specify a domain, exact filename, or exact console
output. A personal finance tracker was chosen because it demonstrates core
course topics: functions, classes, lists, dictionaries, dates, exceptions, file
handling, and JSON persistence.

Money values are rounded to two decimal places. Transaction dates use ISO format
`YYYY-MM-DD`.

## Design Pattern

Pattern: Repository

Location: `JsonFinanceStorage` in `storage.py`

Problem solved: the tracker business logic should not know how data is stored
on disk.

Why simple code was not enough: saving and loading JSON directly inside
`ExpenseTracker` would mix file handling with finance calculations and make
tests harder.

How it is tailored to this project: the repository is one small class with
`load()` and `save()` methods using `pathlib.Path`.

How it is tested: storage tests use `tmp_path` and verify missing-file,
save/load, and invalid JSON behavior.

## How To Run

```bash
python -m course_project
```

With the local virtual environment:

```bash
.venv/bin/python -m course_project
```

## Tests

Run all tests:

```bash
python -m pytest
```

Run only course-project tests:

```bash
python -m pytest tests/unit/test_course_project.py tests/integration/test_course_project_storage.py
```

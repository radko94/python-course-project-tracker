# Control Flow

## Source

Original file: `resources/course_homeworks/controlflow.docx`

Course submission name in the DOCX: `classwork3.py`

Topic: conditionals, loops, validation, multiplication tables, numeric series,
and simple console drawings.

## What This Solves

The package implements the 4 condition tasks and 15 loop tasks from
`controlflow.docx` as pure functions in `classwork3.py`.

The functions return values instead of reading from `input()` or printing
directly. Table and drawing tasks return `list[str]`, so a console wrapper can
print each line if needed.

## Expected Input and Output

Inputs are integers or numeric coefficients matching the DOCX task statements.
Outputs are:

```text
numbers for sums, products, counts, and month days
tuples for quadratic-equation root data
strings for divisibility messages
lists of strings for multiplication tables and shapes
lists of integers for number-printing loop tasks
```

## Assumptions

February has 28 days, as required.

The formula tasks are implemented exactly as the Word equations show:

```text
sum i^2
sum i^2 / (i + 1)
sum (i^2 - 1) / (i^2 + 1)
product (i - 1) / (i + 1)
```

Invalid input raises `ValueError` in the pure functions instead of printing
error messages. This keeps the task logic directly testable.

The consecutive-number task follows the DOCX example for input `17` and returns
`[1, 2, 3, 4, 5, 6, 7, 8, 9]`.

## Tests

Run the control-flow unit tests:

```bash
python -m pytest tests/unit/test_controlflow.py
```

Run coverage for this implementation:

```bash
python -m coverage run --source=src/homeworks/controlflow -m pytest tests/unit/test_controlflow.py
python -m coverage report --fail-under=80
```

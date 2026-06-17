# Classwork 1

## Source

Original file: `resources/course_homeworks/classwork1.docx`

Original task: arithmetic expressions 1-20 and logical expressions 21-40.

## What This Solves

The package implements pure Python functions for the 40 expressions from the
classwork document.  Each expression has a separate function, and helper
functions return the arithmetic values, logical values, or all values in the
original task order.

The required course filename is preserved as:

```text
src/homeworks/classwork1/classwork1.py
```

## Expected Input and Output

The task has no user input.  Running the module prints the value of each
expression on its own line.

```bash
python src/homeworks/classwork1/classwork1.py
```

## Assumptions

Superscript text in the DOCX is implemented as Python exponentiation (`**`).
The word `mod` is implemented as Python modulo (`%`).

Expression 24 appears in the DOCX as `int(7.1 8) <= 7.1 8` without a visible
operator.  It is interpreted as multiplication: `int(7.1 * 8) <= 7.1 * 8`,
because that is the only course-compatible arithmetic expression.

## Tests

Run the classwork 1 unit tests:

```bash
python -m pytest tests/unit/test_classwork1.py
```

Run coverage for the implementation:

```bash
python -m coverage run --source=src/homeworks/classwork1 -m pytest tests/unit/test_classwork1.py
python -m coverage report --fail-under=80
```

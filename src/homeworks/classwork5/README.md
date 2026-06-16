# Classwork 5

## Source

Original file: `resources/course_homeworks/classwork5.docx`

Topic: functions, validation, printing, recursion, strings, and list processing.

## What This Solves

This package implements the ten function tasks from classwork 5:

```text
area(a, h)
distance(x1, y1, x2, y2)
printEmployee(fname, lname, age, position)
calcPrice(...)
makeEquation(p, q)
checkP(a, b, c)
checkAverage(list1, list2)
crypt(string)
series(n)
```

The original file uses `calcPrice` for two different tasks. Python cannot have
two separate functions with the same name in one module, so `calcPrice(*args)`
dispatches by argument count:

```text
3 arguments -> trip price calculation
4 arguments -> food order price printing
```

## Assumptions

The trip bed price and food delivery price are fixed inside the module, as the
task allows choosing arbitrary fixed values.

The Vieta equation task is implemented as:

```text
x^2 - (p + q)x + pq = 0
```

The `crypt` function shifts each character by two Unicode/ASCII code points
using `ord()` and `chr()`, matching the course hint.

## Tests

Run the classwork 5 unit tests:

```bash
python -m pytest tests/unit/test_classwork5.py
```

Run coverage for the implementation:

```bash
python -m coverage run --source=src -m pytest tests/unit/test_classwork5.py
python -m coverage report --fail-under=80
```

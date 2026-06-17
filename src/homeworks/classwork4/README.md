# Classwork 4

## Source

Original file: `resources/course_homeworks/classwork4.docx`

Topic: lists, indexes, slices, numeric filtering, and two-dimensional lists.

## What This Solves

This package implements the 12 classwork list tasks as pure functions in
`src/homeworks/classwork4/classwork4.py`.

The functions support the course input style where values are entered until
the sentinel `s`. Non-numeric values are ignored for the tasks that read
numbers. Functions return values instead of printing so they can be tested
directly.

## Expected Behavior

The implementation covers:

```text
1. collect numeric input and return the list with its length
2. count a symbol in the fixed task list
3. split entered integers into even and odd lists
4. calculate the arithmetic average
5. return numbers at even indexes in reverse order
6. calculate the sum of squares
7. find adjacent pairs whose sum is at most a limit
8. return a sublist from index m to n, inclusive
9. ignore negative numbers and return the list in reverse order
10. calculate the sum at even indexes and product at odd indexes
11. group numbers into rows of at most 3 elements
12. group numbers into rows of length 1, 2, 3, and so on
```

## Assumptions

The sentinel is the lowercase string `s`, matching the DOCX task statement.

Task 3 uses integer parity, so decimal values such as `2.5` are ignored there.

Task 4 returns `None` when no numeric values are entered because the arithmetic
average is undefined.

Task 8 treats the ending index `n` as inclusive.

Task 12 contains an example mismatch: the input ends with `3`, while the shown
last output row ends with `13`. The implementation follows the actual input
values.

## Tests

Run the classwork 4 unit tests:

```bash
python -m pytest tests/unit/test_classwork4.py
```

Run coverage for this implementation:

```bash
python -m coverage run --source=src/homeworks/classwork4 -m pytest \
  tests/unit/test_classwork4.py
python -m coverage report --fail-under=80
```

# Task Brief: classwork1.docx

## Source

Original file: `resources/course_homeworks/classwork1.docx`

Original task/page: arithmetic expressions 1-20 and logical expressions 21-40

Verification status: verified from extracted DOCX XML on 2026-06-16

## Topic

Main topic: arithmetic operators, exponentiation, modulo, `int()` conversion,
comparison operators, and boolean logic.

## Required Filename

Required filename, if explicitly stated: `classwork1.py`

## Task

Calculate the values of the expressions in Python and print the value of each
expression on a separate line.

## Arithmetic Expressions

Tasks 1-20 cover:

- exponentiation with integer and decimal powers;
- grouping with parentheses;
- modulo using `mod`;
- integer conversion with `int()`;
- arithmetic series-like sums.

## Logical Expressions

Tasks 21-40 cover:

- numeric comparisons;
- comparison of arithmetic expression results;
- equality with exponentiation and modulo;
- `not`, `and`, and `or` boolean expressions.

## Implementation Notes

Superscript text in the DOCX is represented with Python `**`.
The word `mod` is represented with Python `%`.

Expression 24 is written in the source as `int(7.1 8) <= 7.1 8`; the missing
operator is treated as multiplication, so the Python expression is
`int(7.1 * 8) <= 7.1 * 8`.

## Testing Notes

Tests should verify all 40 calculated values and confirm that the console
wrapper prints exactly 40 lines in task order.

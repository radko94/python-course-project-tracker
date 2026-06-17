# Classwork 4

Source: `resources/course_homeworks/classwork4.docx`

Topic: list processing and two-dimensional lists.

## Tasks

1. Read numbers into a list until `s`; ignore non-numeric values; print the
   list and its length.
2. Count how many times an entered symbol occurs in
   `['a', 'b', 'a', 'a', 'b', 'c', 'b', 'n', 'h', 'd', 'e', 'j', 'k', 'j']`.
3. Read numbers until `s`; put even numbers in one list and odd numbers in
   another; ignore non-numeric values; print both lists and their lengths.
4. Read numbers until `s`; ignore non-numeric values; print the arithmetic
   average.
5. Read numbers until `s`; print the numbers at even indexes in reverse order.
6. Read numbers until `s`; print the sum of their squares.
7. Read numbers until `s`, then read a positive integer `limit`; print every
   two adjacent elements whose sum is less than or equal to `limit`.
8. Read numbers until `s`, then read two numbers `m` and `n`; print the sublist
   of elements with indexes from `m` to `n`.
9. Read numbers until `s`; store them except for negative numbers; print the
   list in reverse order.
10. Read numbers until `s`; print the sum of numbers at even indexes and the
    product of numbers at odd indexes.
11. Read numbers until `s`; store them in a two-dimensional list with at most
    3 elements on each row; print the rows.
12. Read numbers until `s`; store them in a two-dimensional list where row
    lengths are 1, 2, 3, and so on, except possibly the last row; print the
    rows.

## Implementation Notes

The implementation keeps the course behavior in pure functions under
`src/homeworks/classwork4/`. Console printing can be added as thin wrappers if
needed for direct submission, but the tested logic returns lists, numbers, or
tuples.

The task 12 DOCX example appears to have a typo: the input ends with `3`, but
the output shows `13`. Tests follow the input values.

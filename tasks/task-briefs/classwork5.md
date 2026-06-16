# Task Brief: classwork5.docx

## Source

Original file: `resources/course_homeworks/classwork5.docx`

Original task/page: tasks 1-10

Verification status: verified from extracted DOCX text on 2026-06-16

## Topic

Main topic: functions, validation, printed output, recursion, strings, and lists.

## Required filename

Required filename, if explicitly stated: not specified in the extracted task.

## Tasks

### Task 1

Original requirement: Write `area(a, h)` to calculate triangle area by side and height.

Expected input: side `a`, height `h`

Expected output: return area as a real number; return `-1` for negative values.

Implementation notes: use `a * h / 2`.

Testing notes: normal triangle, zero value, negative input.

### Task 2

Original requirement: Write `distance(x1, y1, x2, y2)` to calculate distance between two points.

Expected input: coordinates of two points.

Expected output: return calculated distance.

Implementation notes: use Euclidean distance.

Testing notes: 3-4-5 triangle, same point, negative coordinates.

### Task 3

Original requirement: Write `printEmployee(fname, lname, age, position)` to print employee data.

Expected input: first name, last name, age, position.

Expected output:

```text
Name: Ivan Ivanov
Age: 34
Position: Manager
```

Implementation notes: print an error message for negative age; return nothing.

Testing notes: use `capsys` for normal and negative age output.

### Task 4

Original requirement: Write `calcPrice(days, beds, ticket)` to calculate trip price.

Expected input: days, room beds, ticket price.

Expected output: return calculated price.

Implementation notes: use fixed bed price inside the function and add double ticket price.

Testing notes: verify formula with fixed price.

### Task 5

Original requirement: Write
`calcPrice(pizza_price, pizza_amount, drink_price, drinks_amount)` to print
food order price.

Expected input: pizza price/count and drink price/count.

Expected output: print total order price with fixed delivery; print error for negative values.

Implementation notes: duplicate `calcPrice` name conflicts with task 4 in
Python; dispatch by argument count.

Testing notes: normal order, negative price or amount.

### Task 6

Original requirement: Write `makeEquation(p, q)` to construct and print the
quadratic equation with roots `p` and `q`.

Expected input: two numeric roots.

Expected output: print equation as a string.

Implementation notes: use Vieta formula `x^2 - (p + q)x + pq = 0`.

Testing notes: positive roots and mixed-sign roots.

### Task 7

Original requirement: Write `checkP(a, b, c)` to check whether the numbers form
a Pythagorean triple.

Expected input: three numbers.

Expected output: return `True` or `False`.

Implementation notes: task states `c^2 = a^2 + b^2`.

Testing notes: true and false triples.

### Task 8

Original requirement: Write `checkAverage(list1, list2)` to compare arithmetic
averages of two lists.

Expected input: two lists of numbers.

Expected output: return `True` or `False`.

Implementation notes: empty-list average is treated as not equal.

Testing notes: equal averages, different averages, empty list.

### Task 9

Original requirement: Write `crypt(string)` to replace each letter with the
letter two positions after it.

Expected input:

```text
abcd
```

Expected output:

```text
cdef
```

Implementation notes: use `ord()` and `chr()` as suggested.

Testing notes: course example and empty string.

### Task 10

Original requirement: Write recursive `series(n)` for the sequence `1, 1, 1, 3, 5, 9, 17, ...`.

Expected input: positive integer `n`.

Expected output: return the n-th element.

Implementation notes: first three elements are `1`; every next element is the
sum of the previous three.

Testing notes: first values, later value, invalid `n`.

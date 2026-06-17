# Task Brief: Loops and Conditionals Excercises.pdf

## Source

Original file: `resources/course_materials/Loops and Conditionals Excercises.pdf`

Original task/page: exercise tasks 1-15

Verification status: verified with `pdftotext -layout` on 2026-06-17. The
original filename spelling is preserved.

## Topic

Main topic: conditionals, loops, string input, number ranges, validation, and
simple pattern printing.

## Required filename

Required filename, if explicitly stated: not specified in extracted text.

## Tasks

### Task 1

Find all numbers divisible by both 7 and 5 between 1500 and 2700 inclusive.

### Task 2

Convert temperatures from Celsius to Fahrenheit and Fahrenheit to Celsius.

Example output:

```text
60 C is 140 in Fahrenheit
45 F is 7 in Celsius
```

### Task 3

Print this pattern with nested loops:

```text
*
**
***
****
*****
****
***
**
*
```

### Task 4

Read a word from the user, reverse it, and print it.

### Task 5

Count even and odd numbers in a sequence.

Example input: `(1,2,3,4,5,6,7,8,9)`

Expected output:

```text
Number of even numbers: 4
Number of odd numbers: 5
```

### Task 6

Print all numbers from 0 to 10 except 3 and 6, using `continue`.

### Task 7

Print Fibonacci numbers from 0 to 50.

Expected output:

```text
0, 1, 1, 2, 3, 5, 8, 13, 21, 34
```

### Task 8

For numbers 1 to 50, print `Fizz` for numbers divisible by 3, `Buzz` for
numbers divisible by 5, and `FizzBuzz` for numbers divisible by both 3 and 5.

### Task 9

Accept text lines until an empty line, then print each entered line in lowercase.

### Task 10

Accept a string and count letters and digits.

Example input: `Python 3.2`

Expected output:

```text
Letters 6
Digits 2
```

### Task 11

Accept numbers until an empty line, then print them in ascending order.

Example input:

```text
1
5
2
7
-1
```

Expected output:

```text
[-1, 1, 2, 5, 7]
```

### Task 12

Validate a password with these rules:

- at least one lowercase letter `[a-z]`;
- at least one uppercase letter `[A-Z]`;
- at least one digit `[0-9]`;
- at least one special symbol from `$#@`;
- minimum length 6;
- maximum length 16.

### Task 13

Find numbers from 100 to 400 inclusive where every digit is even. Print the
results as a comma-separated sequence.

### Task 14

Convert a dog's age from human years to dog years. The first two dog years count
as 10.5 human years each; every following dog year counts as 4 human years.

Example:

```text
Input a dog's age in human years: 15
The dog's age in dog's years is 73
```

### Task 15

Convert a month name to the number of days in that month.

Example:

```text
Input the name of Month: February
No. of days: 28/29 days
```

## Implementation notes

Prefer pure functions for conversion, filtering, counting, and validation.
Keep user input and printing in thin wrappers if console programs are required.

## Testing notes

Test normal examples, boundary ranges, invalid password cases, empty input for
sentinel tasks, and month-name capitalization assumptions.

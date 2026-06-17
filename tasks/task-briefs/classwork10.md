# Task Brief: classwork10.docx

## Source

Original file: `resources/course_homeworks/classwork10.docx`

Original task/page: tasks 1-10

Verification status: verified from extracted DOCX text on 2026-06-16

## Topic

Main topic: strings, word counting, `math.pi`, rounding, octal/hex formatting,
and signed number formatting.

## Required filename

Required filename, if explicitly stated: not specified in the extracted task.

## Tasks

### Task 1

Original requirement: read a string and swap every two neighboring characters.

Expected input: `abcdef`

Expected output: `badcfe`

Implementation notes: leave the last character unchanged for odd-length input.

Testing notes: course example, odd length, empty string.

### Task 2

Original requirement: replace `s` with `ab`, `a` with `bb`, then `bbb` with `x`.

Expected input: `sbsass`

Expected output: `xxxxx`

Implementation notes: apply replacements in the exact required sequence.

Testing notes: course example and input without matching characters.

### Task 3

Original requirement: cut the string through the last occurrence of `s`, inclusive.

Expected input: `absmnklsoksjifk`

Expected output: `absmnklsoks`

Implementation notes: if no `s` exists, return the original string.

Testing notes: course example, no `s`, string ending in `s`.

### Task 4

Original requirement: construct a new string from the first two and last two
characters.

Expected input: `intelligence`

Expected output: `ince`

Implementation notes: strings with four or fewer characters are returned as-is.

Testing notes: course example and short strings.

### Task 5

Original requirement: count words in a sentence.

Expected input: sentence string.

Expected output: number of words, not characters.

Implementation notes: use whitespace splitting.

Testing notes: multiple spaces and empty string.

### Task 6

Original requirement: insert the second string into the middle of the first; if
the first string has odd length, replace the middle character.

Expected input: `hello`, `never`

Expected output: `heneverlo`

Implementation notes: use integer midpoint.

Testing notes: course example and even-length first string.

### Task 7

Original requirement: print the length of the longest word in a sentence.

Expected input: sentence string.

Expected output: longest word length.

Implementation notes: empty sentence returns `0`.

Testing notes: normal sentence and empty string.

### Task 8

Original requirement: calculate sphere volume by radius, rounded to three
decimal places, using `math.pi`.

Expected input: radius.

Expected output: volume rounded to 3 decimals.

Implementation notes: negative radius is invalid for the reusable function.

Testing notes: zero, positive radius, negative radius.

### Task 9

Original requirement: print a positive integer in octal and hexadecimal systems
on one line.

Expected input: positive integer.

Expected output: octal and hexadecimal representation.

Implementation notes: return lowercase hexadecimal.

Testing notes: normal integer, zero, negative value.

### Task 10

Original requirement: print a number with an explicit sign.

Expected input: number.

Expected output: signed number, for example `+2`.

Implementation notes: use Python sign formatting.

Testing notes: positive, negative, and zero values.

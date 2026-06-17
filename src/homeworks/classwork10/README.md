# Classwork 10

## Source

Original file: `resources/course_homeworks/classwork10.docx`

Topic: string manipulation, word counting, mathematical formatting, and numeric
base formatting.

## What This Solves

This package implements the ten classwork 10 tasks as pure functions:

```text
swap_adjacent_characters(text)
replace_sequence(text)
cut_through_last_s(text)
construct_from_edges(text)
count_words(sentence)
insert_in_middle(first, second)
longest_word_length(sentence)
sphere_volume(radius)
format_octal_hex(number)
format_with_sign(number)
```

## Assumptions

If no `s` exists in task 3, `cut_through_last_s` returns the original string.

For task 4, strings of four or fewer characters are returned unchanged because
the requested first-two/last-two construction would otherwise duplicate
characters.

Task 9 says the user enters a positive integer, so negative values raise
`ValueError` in the reusable function.

## Tests

Run the unit tests:

```bash
python -m pytest tests/unit/test_classwork10.py
```

Run coverage:

```bash
python -m coverage run --source=src -m pytest tests/unit/test_classwork10.py
python -m coverage report --fail-under=80
```

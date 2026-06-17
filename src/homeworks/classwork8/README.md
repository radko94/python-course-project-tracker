# Classwork 8

## Source

Original file: `resources/course_homeworks/classwork8.docx`

Topic: file handling, CSV parsing, simple plotting data, and folder/file operations.

## What This Solves

This package implements the five classwork 8 tasks:

```text
string_data.txt -> string_reverse.txt
int_data.txt -> doubled_ints.txt
mixed_data.txt -> numbers.txt and names.txt
math_data.csv -> parsed x/y lists and optional green plot image
filenames.txt -> install/*.txt files and install folder size
```

## Expected Input And Output

Task 1 reads one text file line by line and writes the same lines in reverse order.

Task 2 reads one integer per line and writes doubled integers, one per line.

Task 3 reads lines with a student number and name, then writes numbers and names to separate files.

Task 4 reads CSV rows containing two numbers. The first column is used as x values and the second as y values. Plotting is available through `save_green_plot()` or `save_math_csv_plot()`.

Task 5 reads one filename per line, creates an `install` folder, creates `.txt` files in it, and calculates the folder size.

## Assumptions

Blank record lines are ignored for integer, student, CSV, and filename files.

Install filenames are reduced to their base name before file creation, so path fragments from input cannot write outside the install folder.

If an install filename already ends in `.txt`, the extension is not duplicated.

Folder size follows the course reminder:

```text
1 MB = 1024 B
```

Matplotlib is optional. Tests use a fake plotter and do not open a GUI.

## Tests

Run the classwork 8 unit tests:

```bash
python -m pytest tests/unit/test_classwork8.py
```

Run coverage for this implementation:

```bash
python -m coverage run --source=src/homeworks/classwork8 -m pytest tests/unit/test_classwork8.py
python -m coverage report --fail-under=80
```

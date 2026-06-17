# Task Brief: classwork8.docx

## Source

Original file: `resources/course_homeworks/classwork8.docx`

Original task/page: tasks 1-5

Verification status: verified from extracted DOCX text on 2026-06-16

## Topic

Main topic: file handling, CSV files, plotting with `matplotlib.pyplot`, and folder/file operations.

## Required Filenames

The task explicitly names these input and output files:

```text
string_data.txt
string_reverse.txt
int_data.txt
doubled_ints.txt
mixed_data.txt
numbers.txt
names.txt
math_data.csv
filenames.txt
install/
```

## Tasks

### Task 1

Original requirement: read `string_data.txt` line by line, reverse the order of the lines, and write them to `string_reverse.txt`.

Expected input: text file with one or more lines.

Expected output: text file containing the same lines in reverse order.

Implementation notes: use `join()` for strings.

Testing notes: normal multi-line file and empty file.

### Task 2

Original requirement: read `int_data.txt` line by line, multiply every read number by 2, and write the results to `doubled_ints.txt`.

Expected input: text file with one integer per line.

Expected output: text file with doubled integers, one per line.

Implementation notes: convert data types after reading.

Testing notes: positive, negative, zero, blank line, and invalid integer input.

### Task 3

Original requirement: read `mixed_data.txt`, where each line contains one integer and one string for student number and name. Generate `numbers.txt` and `names.txt`.

Expected input: text file with `number name` pairs.

Expected output: one file with numbers and one file with names.

Implementation notes: use `split()` to separate each line into pairs.

Testing notes: normal records, missing name, and invalid number.

### Task 4

Original requirement: read `math_data.csv`, where each line contains a pair of comma-separated numbers. Build one list from the first position and one list from the second position. Draw a green graph using `pyplot` from `matplotlib`.

Expected input: CSV file with two numeric columns.

Expected output: x values, y values, and optionally a generated plot image.

Implementation notes: the task suggests using `replace("\n", "")`; using Python's CSV reader also removes line endings correctly.

Testing notes: CSV parsing, invalid row length, invalid numeric value, and plotting through a fake plotter to avoid GUI requirements.

### Task 5

Original requirement: read `filenames.txt`, create an `install` folder, create files inside it using the names from `filenames.txt` with `.txt` extension, and print the folder size in megabytes.

Expected input: text file with one filename per line.

Expected output: `install` directory containing generated `.txt` files and a folder size in MB.

Implementation notes: the course reminder states `1 MB = 1024 B`.

Testing notes: generated files, safe `.txt` suffix handling, and recursive folder size calculation.

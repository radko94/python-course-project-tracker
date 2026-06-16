# Course Context

## Course identity

Course: `CS338 - Python Programming`

This repository supports a university Python Programming course project, homework preparation, classwork task solving, and exam preparation.

The project must remain compatible with the actual course materials stored in:

```text
resources/course_materials/
resources/course_homeworks/
```

The work must be understandable, defensible, and suitable for a university course defense.

## Course purpose

The course focuses on building fundamental Python programming knowledge and practical problem-solving skills.

Main goals:

* understand basic Python syntax;
* write console-based Python programs;
* solve algorithmic problems;
* use variables, expressions, operators, conditionals, and loops;
* work with Python data structures;
* define and use functions;
* use modules and standard libraries;
* read and write files;
* handle exceptions;
* create object-oriented Python programs;
* understand and apply basic design patterns where useful;
* prepare and defend an individual course project.

## Assessment context

The final grade is based on:

```text
Course project and defense: up to 36 points
Attendance and class participation: up to 10 points
Written/electronic exam with open questions: up to 54 points
Total: 100 points
```

Grade scale:

```text
36-50 points: Среден (3)
51-65 points: Добър (4)
66-80 points: Много добър (5)
81-100 points: Отличен (6)
```

Minimum requirements for a positive final grade:

```text
At least 14 points from semester control
At least 22 points from the exam procedure
```

## Expected project style

The course expects mostly console-based Python programs.

The implementation should use professional structure, but it must not become unnecessarily complex.

Preferred style:

```text
pure function -> unit test -> thin console wrapper
```

This allows:

* easy testing;
* readable code;
* reusable logic;
* simple console behavior;
* better project defense.

Do not implement everything as one large script unless a task explicitly requires one file.

## Main course topics

The course materials cover:

```text
Python basics
variables
data types
None
comments
input()
print()
arithmetic operators
assignment operators
boolean expressions
if / elif / else
for loops
while loops
break
continue
pass
lists
multidimensional lists
tuples
sets
dictionaries
functions
arguments
default arguments
return values
scope
global variables
lambda expressions
generators
exceptions
assertions
modules
imports
standard libraries
math
random
datetime
sys
os
file handling
CSV files
Pillow
matplotlib / pyplot
classes
objects
constructors
destructors
attributes
methods
encapsulation
abstraction
basic OOP modeling
design patterns
```

## Course materials

Primary course materials are stored in:

```text
resources/course_materials/
```

Known materials:

```text
CS338.pdf
Python.pdf
Python_Lecture_1.pdf
Python_Lecture_2.pdf
Python_Lecture_3.pdf
Python_Lecture_4.pdf
Python_Lecture_5.pdf
Python_Handout_2_2.pdf
Python_Handout_4.pdf
Python_Status_Credits_Grading.pdf
Loops and Conditionals Exercises.pdf
Functions Exercises.pdf
Classes with logic Exercises.pdf
PythonNotesForProfessionals.pdf
```

## Homework and classwork materials

Homework/classwork files are stored in:

```text
resources/course_homeworks/
```

Known files:

```text
classwork1.docx
controlflow.docx
classwork4.docx
classwork5.docx
classwork8.docx
classwork9.docx
classwork10.docx
```

## Homework topic map

### `classwork1.docx`

Focus:

```text
arithmetic expressions
logical expressions
operator precedence
modulo
integer conversion
boolean logic
printing results line by line
```

Expected output style:

```text
print each expression result on a separate line
```

### `controlflow.docx`

Focus:

```text
conditionals
loops
month day calculation
multiplication tables
quadratic equations
complex roots
divisibility checks
numeric intervals
sums and products
console shapes
```

The file explicitly requires all programs to be written in one file named:

```text
classwork3.py
```

Preserve this requirement when solving that homework directly.

### `classwork4.docx`

Focus:

```text
lists
input until sentinel value "s"
numeric validation
even/odd filtering
averages
reversed output
slicing
sum of squares
pairwise sums
2D lists
variable row sizes
```

The file explicitly requires all programs to be written in one file named:

```text
classwork4.py
```

Preserve this requirement when solving that homework directly.

### `classwork5.docx`

Focus:

```text
functions
input validation
triangle area
distance between points
employee printing
trip price calculation
food order price calculation
Vieta formulas
Pythagorean triples
list average comparison
Caesar-style string encryption
recursive numeric series
```

This file is a strong target for pure functions and pytest unit tests.

### `classwork8.docx`

Focus:

```text
file reading
file writing
line processing
string reversal
integer conversion
CSV parsing
matplotlib plotting
directory creation
generated files
folder size calculation
```

This file should use integration tests with temporary directories and fixture files.

### `classwork9.docx`

Focus:

```text
dates
time calculations
day-of-year calculation
difference between dates
adding days/months
time until midnight
pizza order delivery time
random number game
Cows and Bulls game
```

Randomness and user input must be isolated for testing.

### `classwork10.docx`

Focus:

```text
string manipulation
swapping adjacent characters
replace chains
substring cutting
string slicing
word counting
inserting strings in the middle
longest word length
math.pi
rounding
octal formatting
hexadecimal formatting
signed number formatting
```

This file is a strong target for pure string utility functions and parametrized tests.

## Exercise materials topic map

### `Loops and Conditionals Exercises.pdf`

Focus:

```text
divisibility
temperature conversion
nested-loop patterns
reverse words
even/odd counting
continue
Fibonacci
FizzBuzz
lowercase conversion
letters and digits counting
sorting user input
password validation
even-digit numbers
dog years
month days
multiplication table
number patterns
dictionary merging
```

### `Functions Exercises.pdf`

Focus:

```text
maximum of three numbers
sum of list
reverse string
factorial
range checking
unique values
prime checking
even-number filtering
palindrome checking
function-based problem decomposition
```

### `Classes with logic Exercises.pdf`

Focus:

```text
Library / Book
ConcertHall / Person
Account / Card
LoginManager / User
```

Important OOP concepts:

```text
attributes
methods
state
validation logic
authentication state
object relationships
lists of objects
dictionaries of objects
console menu
getpass usage
```

## Implementation guidance

When solving course tasks:

* preserve the task behavior;
* preserve expected output when examples are given;
* preserve required filenames when explicitly stated;
* translate Bulgarian task statements carefully;
* do not invent extra requirements;
* do not hide beginner logic behind excessive abstraction;
* do not overuse classes;
* use classes when the task requires OOP;
* prefer testable pure functions;
* keep console input/output separate from logic;
* use pathlib for file paths;
* use pytest for tests.

## Testing implications

The course tasks naturally split into:

```text
unit-testable logic:
  arithmetic
  conditions
  list processing
  string processing
  functions
  validation
  OOP methods

integration-testable logic:
  console wrappers
  file I/O
  CSV processing
  plotting
  generated directories
  games
```

Testing should use:

```text
pytest
tmp_path
monkeypatch
capsys
parametrize
```

## Design-pattern implications

The course mentions design patterns, but the current homework materials are mostly beginner-level.

Use design patterns only when they help the final project or larger task structure.

Potentially useful patterns:

```text
Strategy
Factory Method
Repository
Command
Adapter
Facade
Observer
```

Do not add design patterns to small homework functions unless explicitly useful.

## Subagent implications

The available course context can be split between agents:

```text
explorer:
  analyze course files, task briefs, existing code, and project structure

docs-researcher:
  verify Python APIs, pytest, Ruff, mypy, design patterns, and official documentation

implementer:
  implement production code from normalized task briefs

tester:
  write and run unit/integration tests

reviewer:
  check correctness, simplicity, course compatibility, and missing tests
```

Agents must avoid editing the same files at the same time.

## Important principle

This project should look better than ordinary class scripts, but it must still be explainable as a Python Programming university project.

Use clean architecture only where it helps.

Prefer clarity over cleverness.

# Coding Standards

## Purpose

This file defines the Python coding standards for this repository.

The goal is to produce code that is:

* correct;
* readable;
* testable;
* course-compatible;
* easy to defend during a university project defense;
* professional without unnecessary overengineering.

## General principles

Follow these principles:

```text
Simple is better than complex.
Explicit is better than implicit.
Readability counts.
Prefer clarity over cleverness.
Write code that can be explained during defense.
```

Do not use advanced abstractions when simple Python is enough.

## Python version

Use modern Python 3.

Prefer syntax and features compatible with current Python 3 versions unless `pyproject.toml` specifies a stricter version.

Do not use outdated Python 2 syntax.

## Formatting

Use consistent formatting.

Rules:

* use 4 spaces for indentation;
* keep lines reasonably short;
* separate logical blocks with blank lines;
* avoid trailing whitespace;
* avoid large dense functions;
* use Ruff formatting when configured.

Preferred command:

```bash
python -m ruff format .
```

Check formatting with:

```bash
python -m ruff format --check .
```

## Naming

Use clear names.

Rules:

```text
modules: snake_case.py
packages: snake_case
functions: snake_case
variables: snake_case
constants: UPPER_SNAKE_CASE
classes: PascalCase
test files: test_*.py
test functions: test_*
```

Good examples:

```python
def calculate_triangle_area(base: float, height: float) -> float:
    ...

class LoginManager:
    ...

MAX_ATTEMPTS = 10
```

Bad examples:

```python
def calc(x, y):
    ...

class loginmanager:
    ...

a = 10
```

Short names are allowed only for obvious local variables, such as loop counters or mathematical coordinates.

## Imports

Place imports at the top of the file.

Order imports like this:

```python
import os
import sys
from pathlib import Path

from third_party_package import something

from python_course_project.module import function
```

Rules:

* avoid wildcard imports;
* avoid unused imports;
* prefer explicit imports;
* keep imports sorted;
* do not import inside functions unless there is a clear reason.

Avoid:

```python
from math import *
```

Prefer:

```python
import math
```

or:

```python
from math import sqrt
```

## Functions

Prefer small, focused functions.

A function should do one clear thing.

Rules:

* use descriptive names;
* use type hints for public functions;
* return values instead of printing when possible;
* keep console input/output separate from logic;
* validate inputs when the task requires it;
* avoid hidden side effects;
* avoid modifying arguments unless clearly intended.

Preferred style:

```python
def is_even(number: int) -> bool:
    return number % 2 == 0
```

Avoid mixing input, logic, and output:

```python
def task() -> None:
    number = int(input("Number: "))
    if number % 2 == 0:
        print("Even")
```

Prefer:

```python
def is_even(number: int) -> bool:
    return number % 2 == 0


def run_even_check() -> None:
    number = int(input("Number: "))
    print("Even" if is_even(number) else "Odd")
```

## Console input/output

Console I/O is allowed because the course uses console programs.

Rules:

* keep `input()` and `print()` in wrapper functions;
* keep business logic in pure functions;
* preserve exact output if the task gives expected output;
* use simple prompts;
* do not make tests depend on manual input.

Good structure:

```python
def calculate_average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)


def main() -> None:
    numbers = []
    # input loop here
    print(calculate_average(numbers))
```

## Type hints

Use type hints for public functions and non-obvious return values.

Examples:

```python
def reverse_string(value: str) -> str:
    return value[::-1]


def filter_even_numbers(numbers: list[int]) -> list[int]:
    return [number for number in numbers if number % 2 == 0]
```

Do not overcomplicate beginner code with unnecessary generic typing.

Use simple built-in generics:

```python
list[int]
dict[str, int]
tuple[int, int]
```

## Docstrings

Use docstrings for:

* modules with non-trivial purpose;
* public functions;
* classes;
* complex algorithms;
* design pattern implementations.

Example:

```python
def factorial(number: int) -> int:
    """Return the factorial of a non-negative integer."""
    ...
```

Do not add useless docstrings that only repeat the function name.

## Comments

Use comments only when they explain why something is done.

Avoid comments that repeat obvious code.

Bad:

```python
# Add one
counter += 1
```

Good:

```python
# The task uses 1-based positions, while Python lists use 0-based indexes.
index = position - 1
```

## Error handling

Use exceptions carefully.

Rules:

* validate user input when required;
* do not silence errors without reason;
* do not use bare `except:`;
* catch specific exceptions;
* return clear error values only when the task explicitly requires it;
* keep beginner task behavior compatible with the task statement.

Avoid:

```python
try:
    value = int(text)
except:
    pass
```

Prefer:

```python
try:
    value = int(text)
except ValueError:
    return None
```

## File paths

Use `pathlib.Path`.

Avoid hardcoded absolute paths.

Good:

```python
from pathlib import Path


def read_lines(file_path: Path) -> list[str]:
    return file_path.read_text(encoding="utf-8").splitlines()
```

Bad:

```python
open("C:/Users/user/Desktop/file.txt")
```

For file tasks, functions should accept input/output paths as arguments.

## File I/O

Rules:

* use UTF-8 encoding unless the task requires another encoding;
* keep read/write logic testable;
* do not overwrite unrelated files;
* keep generated files inside expected output directories;
* use `tmp_path` in tests;
* verify generated file content in tests.

Preferred:

```python
def double_numbers(input_path: Path, output_path: Path) -> None:
    numbers = [int(line) for line in input_path.read_text(encoding="utf-8").splitlines()]
    output_path.write_text(
        "\n".join(str(number * 2) for number in numbers),
        encoding="utf-8",
    )
```

## Classes and OOP

Use classes when:

* the task explicitly requires classes;
* modeling real-world entities;
* maintaining state;
* grouping related behavior and data;
* implementing justified design patterns.

Do not use classes for tiny one-function tasks.

Good class use:

```python
class Book:
    def __init__(self, title: str, author: str, price: float) -> None:
        self.title = title
        self.author = author
        self.price = price
```

Bad class use:

```python
class Calculator:
    def add(self, a: int, b: int) -> int:
        return a + b
```

For course OOP tasks, preserve required attributes and methods.

## Data structures

Use the simplest correct data structure.

Guidelines:

```text
list: ordered collection, user-entered numbers, task rows, mutable sequences
tuple: fixed group of values, coordinates, date parts, immutable pairs
set: unique values, membership checks, duplicate removal
dict: key-value lookup, username -> User, task id -> result
collections.Counter: character, word, digit, or category counts
collections.defaultdict: grouping values by key
collections.deque: queue-like behavior, recent history, turn/order processing
dataclass: simple stateful model with mostly attributes
class: object with state and behavior
```

Prefer dictionaries when fast lookup by key is needed, such as `username -> User`.

Prefer built-in collections before custom classes. Add a custom class only when
the data has meaningful behavior, validation, state changes, or course-required
methods.

Use `dataclasses.dataclass` only when it makes an OOP model clearer and does
not hide beginner course logic. For course tasks that explicitly require a
constructor or printed method behavior, preserve that requirement.

Avoid advanced structures when a simple loop over a `list` or `dict` is easier
to explain during defense.

## Design patterns

Use design patterns only when justified.

Before adding a pattern, check:

```text
Does this solve a real problem?
Is simple code insufficient?
Can the pattern be explained during defense?
Can the pattern be tested?
Is the implementation still readable?
```

Do not use design patterns only to make the project look advanced.

## Dependencies

Do not add dependencies without justification.

Allowed/common dependencies:

```text
pytest
coverage.py / pytest-cov
ruff
mypy
matplotlib
Pillow
```

Before adding a new dependency:

1. check if the standard library is enough;
2. research official documentation;
3. document why the dependency is needed;
4. update project configuration.

## Standard library preference

Prefer the Python standard library when it is enough.

Useful standard modules for this course:

```text
math
random
datetime
csv
pathlib
os
sys
getpass
typing
```

## Testing compatibility

Code must be easy to test.

Rules:

* pure functions first;
* console wrappers second;
* file paths passed as parameters;
* random behavior injectable or mockable;
* printed output testable with `capsys`;
* input testable with `monkeypatch`.

## Course compatibility

Course task requirements override generic style preferences.

When a task explicitly requires:

```text
specific filename
specific output
all programs in one file
specific class names
specific method names
specific input format
```

preserve that requirement.

For structured project code, reusable logic may still be extracted, but the direct submission wrapper must remain compatible.

## Avoid overengineering

Do not add:

* unnecessary inheritance;
* unnecessary abstract base classes;
* unnecessary factories;
* unnecessary configuration systems;
* unnecessary dependency injection containers;
* unnecessary frameworks;
* unnecessary async code;
* unnecessary decorators;
* unnecessary metaprogramming.

The project should look clean, not inflated.

## Validation

Use these commands when applicable:

```bash
python -m ruff check .
python -m ruff format --check .
python -m mypy src
python -m pytest
```

Fix issues before finalizing changes.

## Final standard

Every implemented task should satisfy:

```text
correct behavior
course requirement match
readable Python
testable logic
clear names
minimal complexity
passing tests
```

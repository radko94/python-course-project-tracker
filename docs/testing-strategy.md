# Testing Strategy

## Purpose

This file defines the testing strategy for this Python course project.

The goal is to make the code:

* correct;
* easy to verify;
* safe to change;
* compatible with the course tasks;
* suitable for university project defense.

Testing must support both simple homework tasks and larger project features.

## Main testing framework

Use `pytest` as the main testing framework.

Use tests for:

```text id="ywqg07"
pure functions
input validation
string processing
list processing
mathematical logic
OOP methods
file I/O
CSV processing
console wrappers
random games
date/time calculations
```

## Test structure

Use this structure:

```text id="hco7n0"
tests/
  unit/
  integration/
```

Optional fixture structure:

```text id="dn20fo"
tests/
  fixtures/
    files/
```

Unit tests belong in:

```text id="m35m1p"
tests/unit/
```

Integration tests belong in:

```text id="rwuolx"
tests/integration/
```

## Unit tests

Use unit tests for isolated logic.

Every change to Python files that changes executable behavior must include or
update unit tests for the changed behavior. Integration tests are useful for
console flows and file I/O, but they do not replace unit tests for pure
functions and class methods.

Examples:

```text id="y5kygf"
factorial calculation
prime number check
palindrome check
even-number filtering
triangle area calculation
distance calculation
string reversal
word counting
date calculations
class method behavior
```

Unit tests must not depend on:

```text id="bkcudq"
manual input
real external files
random values without control
current system time without control
network access
absolute paths
```

## Integration tests

Use integration tests for behavior that connects multiple parts.

Examples:

```text id="vlcpd5"
console input/output flows
file reading and writing
CSV processing
generated directories
matplotlib output files
game loops
multi-class workflows
```

Integration tests may use:

```text id="ingqz4"
tmp_path
monkeypatch
capsys
fixtures
```

## Pure function rule

Prefer this structure:

```text id="t6l3p1"
pure function -> unit test -> optional console wrapper
```

Example:

```python id="e1wb2f"
def calculate_rectangle_area(width: float, length: float) -> float:
    return width * length


def run_rectangle_area() -> None:
    width = float(input("Width: "))
    length = float(input("Length: "))
    print(calculate_rectangle_area(width, length))
```

Test the pure function directly.

Test the console wrapper only when required.

## Console input tests

Use `monkeypatch` to test `input()`.

Example:

```python id="54okgx"
def test_console_input(monkeypatch, capsys):
    values = iter(["5", "3"])

    monkeypatch.setattr("builtins.input", lambda _: next(values))

    run_rectangle_area()

    captured = capsys.readouterr()
    assert "15" in captured.out
```

Keep console wrappers thin.

Do not put complex logic directly inside input loops.

## Console output tests

Use `capsys` to test `print()` output.

Example:

```python id="2c6857"
def test_print_employee(capsys):
    print_employee("Ivan", "Ivanov", 34, "Manager")

    captured = capsys.readouterr()

    assert "Name: Ivan Ivanov" in captured.out
    assert "Age: 34" in captured.out
    assert "Position: Manager" in captured.out
```

When the course task gives exact output, test exact output.

When exact spacing is not important, test key parts.

## Parametrized tests

Use `pytest.mark.parametrize` for repeated examples.

Example:

```python id="0chlp0"
import pytest


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (5, True),
        (10, False),
        (13, True),
    ],
)
def test_is_prime(number: int, expected: bool):
    assert is_prime(number) is expected
```

Use parametrization for:

```text id="4q305o"
FizzBuzz
palindromes
prime numbers
factorials
password validation
temperature conversion
month days
dog years
string tasks
numeric boundaries
```

## File I/O tests

Use `tmp_path` for all file tests.

Example:

```python id="gdvq1x"
def test_double_numbers(tmp_path):
    input_path = tmp_path / "int_data.txt"
    output_path = tmp_path / "doubled_ints.txt"

    input_path.write_text("1\n2\n3\n", encoding="utf-8")

    double_numbers(input_path, output_path)

    assert output_path.read_text(encoding="utf-8") == "2\n4\n6"
```

Rules:

* do not depend on files from the real project tree unless explicitly testing fixtures;
* do not use absolute paths;
* create test files inside `tmp_path`;
* assert generated file names;
* assert generated file contents.

## CSV tests

For CSV tasks:

```text id="m9urqc"
create CSV files in tmp_path
read them through the production function
assert parsed values
assert generated output
avoid hardcoded project paths
```

Prefer the standard `csv` module unless the project has a justified dependency.

## Matplotlib tests

For plotting tasks:

```text id="lmd880"
test that the plot function accepts data correctly
test that output files are created when saving plots
avoid requiring visual inspection
avoid opening GUI windows during tests
```

Use a non-interactive backend if needed.

Do not make tests depend on manual graph review.

## Randomness tests

Random behavior must be controlled.

For games such as:

```text id="qs43c0"
Guess the number
Cows and Bulls
```

Rules:

* isolate random number generation;
* allow deterministic values in tests;
* test game logic separately from console input;
* avoid tests that depend on real random output.

Example:

```python id="o5mxkr"
def check_guess(secret: int, guess: int) -> str:
    if guess < secret:
        return "higher"
    if guess > secret:
        return "lower"
    return "correct"
```

Test `check_guess()` directly.

## Date and time tests

For date/time tasks:

```text id="fswl0b"
avoid depending on the real current date/time
pass date/time values as function arguments
test boundary cases
test month/day calculations
test expected course examples
```

If current time is required, isolate it in a small wrapper.

## OOP tests

For classes, test:

```text id="a60wmw"
constructor behavior
attribute initialization
method return values
state changes
validation logic
object relationships
error cases
```

Example class task areas:

```text id="ywc8xa"
Library / Book
ConcertHall / Person
Account / Card
LoginManager / User
```

Test class behavior directly.

Use `capsys` only when the method is required to print.

## Exception tests

Use `pytest.raises` when a function should raise an exception.

Example:

```python id="rj1c58"
import pytest


def test_divide_by_zero_raises_error():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
```

If the course task expects an error message instead of an exception, test the expected message or return value.

## Invalid input tests

Test invalid input when the task mentions validation.

Examples:

```text id="7769uf"
negative triangle side
negative employee age
invalid month number
non-numeric input
empty list
invalid password
expired card
insufficient balance
```

Do not add excessive validation if the task does not require it.

## Coverage

Use coverage to measure tested code.

Target at least 80% total code coverage for implemented Python code.

Coverage must support meaningful tests, not replace them. It is acceptable to
fall below 80% only when the remaining code is trivial wrappers, manual demo
scripts, or intentionally untestable environment glue. Report the reason
clearly.

Preferred commands:

```bash id="s64o1r"
python -m coverage run -m pytest
python -m coverage report
python -m coverage report --fail-under=80
```

Optional HTML report:

```bash id="txhv82"
python -m coverage html
```

Coverage is useful, but correctness matters more than a fake high number.

Do not write meaningless tests only to increase coverage.

## Validation commands

Run relevant commands before finalizing changes.

Full validation:

```bash id="wxzz6c"
python -m pytest
python -m coverage run -m pytest
python -m coverage report
python -m coverage report --fail-under=80
python -m ruff check .
python -m ruff format --check .
python -m mypy src
```

Fast unit validation:

```bash id="2sw2zc"
python -m pytest tests/unit
```

Integration validation:

```bash id="sglinb"
python -m pytest tests/integration
```

Run only the commands relevant to the current task when the change is small.

## Test naming

Use clear test names.

Pattern:

```text id="blkrjv"
test_<function>_<condition>_<expected_result>
```

Examples:

```python id="7wsobc"
def test_factorial_with_zero_returns_one():
    ...


def test_is_prime_with_composite_number_returns_false():
    ...


def test_login_with_correct_password_sets_current_user():
    ...
```

## Test data

Use small, readable test data.

Prefer examples from course materials.

Add edge cases when useful.

Examples:

```text id="gm9jxs"
empty string
single-character string
zero
one
negative number
boundary month values
empty list
single-item list
duplicate values
invalid password
expired card
```

## What must be tested

Every non-trivial implementation should have tests.

Must test:

```text id="bhb7x6"
business logic
validation rules
edge cases
course examples
file outputs
important state changes
```

For homework/classwork implementations, also test:

```text id="k7dctg"
course examples from the original statement
required filenames or generated filenames
required printed output when specified
task-specific invalid input rules
edge cases implied by boundaries
```

Optional tests:

```text id="5yzoh9"
simple one-line wrappers
trivial print-only scripts
manual demo scripts
```

## What not to test

Do not over-test:

```text id="ybjvqv"
Python built-ins
third-party library internals
exact implementation details
private helper behavior when public behavior is enough
trivial variable assignments
```

## Course compatibility

When the task explicitly requires one file, direct homework submission may stay in one file.

For the structured project, still prefer extracting logic into testable functions.

If both are needed:

```text id="xjnily"
src/ contains reusable tested logic
homework wrapper preserves required filename/output
```

## Final testing rule

No non-trivial code change is complete until:

```text id="qvn1te"
relevant tests exist
relevant tests pass
unit tests cover changed Python logic
coverage has been measured for Python implementation work
80% coverage target is met or the shortfall is explained
validation commands are reported
known failures are explained
```

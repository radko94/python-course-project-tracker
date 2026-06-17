"""Pure function solutions for the control-flow homework tasks."""

from cmath import sqrt as complex_sqrt
from math import sqrt


def _require_positive_integer(value: int, name: str) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer")


def _require_ordered_positive_interval(start: int, end: int) -> None:
    _require_positive_integer(start, "start")
    _require_positive_integer(end, "end")
    if start >= end:
        raise ValueError("start must be smaller than end")


def days_in_month(month: int) -> int:
    """Return the number of days in a month, using 28 days for February."""
    month_days = {
        1: 31,
        2: 28,
        3: 31,
        4: 30,
        5: 31,
        6: 30,
        7: 31,
        8: 31,
        9: 30,
        10: 31,
        11: 30,
        12: 31,
    }
    try:
        return month_days[month]
    except KeyError as error:
        raise ValueError("month must be in the interval from 1 to 12") from error


def multiplication_table_to_10(number: int) -> list[str]:
    """Return the multiplication table for numbers from 1 to 9 up to 10."""
    if number < 1 or number > 9:
        raise ValueError("number must be in the interval from 1 to 9")

    return [f"{number} x {multiplier} = {number * multiplier}" for multiplier in range(1, 11)]


def solve_quadratic_equation(a: float, b: float, c: float) -> tuple[str, tuple[complex, ...]]:
    """Return the root type and roots for ax^2 + bx + c = 0."""
    if a == 0:
        raise ValueError("a must not be zero for a quadratic equation")

    discriminant = b**2 - 4 * a * c
    if discriminant > 0:
        first_root = (-b + sqrt(discriminant)) / (2 * a)
        second_root = (-b - sqrt(discriminant)) / (2 * a)
        return "two real roots", (first_root, second_root)

    if discriminant == 0:
        return "one real root", (-b / (2 * a),)

    first_complex_root = (-b + complex_sqrt(discriminant)) / (2 * a)
    second_complex_root = (-b - complex_sqrt(discriminant)) / (2 * a)
    return "two complex roots", (first_complex_root, second_complex_root)


def divisibility_by_2_3_7(number: int) -> str:
    """Return whether a positive integer is divisible by 2, 3, and 7."""
    _require_positive_integer(number, "number")
    if number % 2 == 0 and number % 3 == 0 and number % 7 == 0:
        return "divisible by 2, 3 and 7"
    return "not divisible by 2, 3 and 7"


def sum_positive_to(number: int) -> int:
    """Return the sum of positive integers from 0 to number inclusive."""
    _require_positive_integer(number, "number")
    return sum(range(number + 1))


def multiplication_table_to_20(number: int) -> list[str]:
    """Return the multiplication table of a positive integer up to 20."""
    _require_positive_integer(number, "number")
    return [f"{number} x {multiplier} = {number * multiplier}" for multiplier in range(1, 21)]


def product_from_10_to(number: int) -> int:
    """Return the product of integers from 10 to number inclusive."""
    if number <= 10:
        raise ValueError("number must be greater than 10")

    product = 1
    for current_number in range(10, number + 1):
        product *= current_number
    return product


def sum_even_in_interval(start: int, end: int) -> int:
    """Return the sum of all even numbers in a positive interval."""
    _require_ordered_positive_interval(start, end)
    return sum(number for number in range(start, end + 1) if number % 2 == 0)


def product_odd_in_interval(start: int, end: int) -> int:
    """Return the product of all odd numbers in a positive interval."""
    _require_ordered_positive_interval(start, end)
    product = 1
    found_odd = False
    for number in range(start, end + 1):
        if number % 2 != 0:
            product *= number
            found_odd = True
    return product if found_odd else 0


def count_divisible_by_3_to(number: int) -> int:
    """Return how many integers from 1 to number are divisible by 3."""
    _require_positive_integer(number, "number")
    return number // 3


def sum_squares(number: int) -> int:
    """Return the sum of i^2 for i from 1 to number."""
    _require_positive_integer(number, "number")
    return sum(i**2 for i in range(1, number + 1))


def sum_square_over_next(number: int) -> float:
    """Return the sum of i^2 / (i + 1) for i from 1 to number."""
    _require_positive_integer(number, "number")
    return sum(i**2 / (i + 1) for i in range(1, number + 1))


def sum_square_minus_one_over_square_plus_one(number: int) -> float:
    """Return the sum of (i^2 - 1) / (i^2 + 1) for i from 1 to number."""
    _require_positive_integer(number, "number")
    return sum((i**2 - 1) / (i**2 + 1) for i in range(1, number + 1))


def product_previous_over_next(number: int) -> float:
    """Return the product of (i - 1) / (i + 1) for i from 1 to number."""
    _require_positive_integer(number, "number")
    product = 1.0
    for i in range(1, number + 1):
        product *= (i - 1) / (i + 1)
    return product


def count_negative_divisible_by_7_to(number: int) -> int:
    """Return how many integers from -1 down to number are divisible by 7."""
    if number >= 0:
        raise ValueError("number must be a negative integer")

    return sum(1 for current_number in range(-1, number - 1, -1) if current_number % 7 == 0)


def positive_numbers_with_square_less_than(number: int) -> list[int]:
    """Return all positive integers whose square is less than number."""
    _require_positive_integer(number, "number")
    result = []
    current_number = 1
    while current_number**2 < number:
        result.append(current_number)
        current_number += 1
    return result


def consecutive_numbers_with_pair_sum_at_most(number: int) -> list[int]:
    """Return numbers from each consecutive pair whose sum is at most number."""
    _require_positive_integer(number, "number")
    last_number = 1
    while last_number + last_number + 1 <= number:
        last_number += 1
    return list(range(1, last_number + 1)) if last_number > 1 else []


def draw_hollow_triangle(rows: int, symbol: str = "o") -> list[str]:
    """Return a hollow left-aligned triangle drawn with the chosen symbol."""
    _require_positive_integer(rows, "rows")
    if not symbol:
        raise ValueError("symbol must not be empty")
    if rows == 1:
        return [symbol]

    lines = [symbol]
    for row in range(2, rows):
        lines.append(symbol + " " * (row - 2) + symbol)
    lines.append(symbol * rows)
    return lines


def draw_hollow_square(size: int, symbol: str = "o") -> list[str]:
    """Return a hollow square drawn with the chosen symbol."""
    _require_positive_integer(size, "size")
    if not symbol:
        raise ValueError("symbol must not be empty")
    if size == 1:
        return [symbol]

    border = symbol * size
    middle = symbol + " " * (size - 2) + symbol
    return [border, *[middle for _ in range(size - 2)], border]

"""Pure functions for classwork 4 list and two-dimensional-list tasks."""

from collections.abc import Iterable, Sequence
from math import isfinite

Number = int | float

SENTINEL = "s"
DEFAULT_SYMBOLS = (
    "a",
    "b",
    "a",
    "a",
    "b",
    "c",
    "b",
    "n",
    "h",
    "d",
    "e",
    "j",
    "k",
    "j",
)


def parse_number(value: object) -> Number | None:
    """Return a finite int/float value, or None when the value is not numeric."""
    if isinstance(value, bool):
        return None

    if isinstance(value, int):
        return value

    if isinstance(value, float):
        if isfinite(value):
            return value
        return None

    text = str(value).strip()
    if not text:
        return None

    try:
        return int(text)
    except ValueError:
        try:
            number = float(text)
        except ValueError:
            return None

    if isfinite(number):
        return number
    return None


def collect_numbers(values: Iterable[object], sentinel: str = SENTINEL) -> list[Number]:
    """Collect numeric values until the sentinel, ignoring non-numeric input."""
    numbers: list[Number] = []

    for value in values:
        if str(value).strip() == sentinel:
            break

        number = parse_number(value)
        if number is not None:
            numbers.append(number)

    return numbers


def collect_numbers_with_length(
    values: Iterable[object],
    sentinel: str = SENTINEL,
) -> tuple[list[Number], int]:
    """Return the collected numeric list and its length for task 1."""
    numbers = collect_numbers(values, sentinel)
    return numbers, len(numbers)


def count_symbol(symbol: object, symbols: Sequence[object] = DEFAULT_SYMBOLS) -> int:
    """Return how many times symbol occurs in the fixed task list."""
    return sum(1 for item in symbols if item == symbol)


def split_even_odd(
    values: Iterable[object],
    sentinel: str = SENTINEL,
) -> tuple[list[int], list[int]]:
    """Split integer input into even and odd lists, ignoring invalid values."""
    even_numbers: list[int] = []
    odd_numbers: list[int] = []

    for number in collect_numbers(values, sentinel):
        if not isinstance(number, int):
            continue

        if number % 2 == 0:
            even_numbers.append(number)
        else:
            odd_numbers.append(number)

    return even_numbers, odd_numbers


def average_numbers(values: Iterable[object], sentinel: str = SENTINEL) -> float | None:
    """Return the arithmetic average of entered numbers, or None for no numbers."""
    numbers = collect_numbers(values, sentinel)
    if not numbers:
        return None

    return sum(numbers) / len(numbers)


def even_index_values_reversed(
    values: Iterable[object],
    sentinel: str = SENTINEL,
) -> list[Number]:
    """Return numbers at even indexes in reverse order."""
    numbers = collect_numbers(values, sentinel)
    return numbers[::2][::-1]


def sum_of_squares(values: Iterable[object], sentinel: str = SENTINEL) -> Number:
    """Return the sum of the squares of all entered numbers."""
    return sum(number**2 for number in collect_numbers(values, sentinel))


def adjacent_pairs_with_sum_limit(
    values: Iterable[object],
    limit: Number,
    sentinel: str = SENTINEL,
) -> list[tuple[Number, Number]]:
    """Return adjacent pairs whose sum is less than or equal to limit."""
    numbers = collect_numbers(values, sentinel)
    return [
        (numbers[index], numbers[index + 1])
        for index in range(len(numbers) - 1)
        if numbers[index] + numbers[index + 1] <= limit
    ]


def adjacent_values_with_sum_limit(
    values: Iterable[object],
    limit: Number,
    sentinel: str = SENTINEL,
) -> list[Number]:
    """Return the printed value sequence for qualifying adjacent pairs.

    Consecutive qualifying pairs are merged into one run. This matches the
    flattened output style shown in the course example.
    """
    pairs = adjacent_pairs_with_sum_limit(values, limit, sentinel)
    result: list[Number] = []

    for first, second in pairs:
        if result and result[-1] == first:
            result.append(second)
        else:
            result.extend([first, second])

    return result


def sublist_by_indexes(
    values: Iterable[object],
    start: int,
    end: int,
    sentinel: str = SENTINEL,
) -> list[Number]:
    """Return the sublist from index start to index end, inclusive."""
    if not isinstance(start, int) or not isinstance(end, int):
        raise ValueError("start and end indexes must be integers")

    if start < 0 or end < start:
        raise ValueError("indexes must satisfy 0 <= start <= end")

    numbers = collect_numbers(values, sentinel)
    return numbers[start : end + 1]


def non_negative_numbers_reversed(
    values: Iterable[object],
    sentinel: str = SENTINEL,
) -> list[Number]:
    """Return entered numbers except negative ones, in reverse order."""
    numbers = collect_numbers(values, sentinel)
    return [number for number in numbers if number >= 0][::-1]


def sum_even_indexes_product_odd_indexes(
    values: Iterable[object],
    sentinel: str = SENTINEL,
) -> tuple[Number, Number]:
    """Return the sum at even indexes and product at odd indexes."""
    numbers = collect_numbers(values, sentinel)
    even_index_sum: Number = sum(numbers[::2])
    odd_index_product: Number = 1

    for number in numbers[1::2]:
        odd_index_product *= number

    return even_index_sum, odd_index_product


def group_rows_fixed_size(
    values: Iterable[object],
    row_size: int = 3,
    sentinel: str = SENTINEL,
) -> list[list[Number]]:
    """Group numbers into rows with at most row_size elements."""
    if row_size <= 0:
        raise ValueError("row_size must be positive")

    numbers = collect_numbers(values, sentinel)
    return [
        numbers[index : index + row_size]
        for index in range(0, len(numbers), row_size)
    ]


def group_rows_by_row_number(
    values: Iterable[object],
    sentinel: str = SENTINEL,
) -> list[list[Number]]:
    """Group numbers into rows of length 1, 2, 3, ... until numbers end."""
    numbers = collect_numbers(values, sentinel)
    rows: list[list[Number]] = []
    row_size = 1
    index = 0

    while index < len(numbers):
        rows.append(numbers[index : index + row_size])
        index += row_size
        row_size += 1

    return rows

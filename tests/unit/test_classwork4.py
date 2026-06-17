import pytest

from homeworks.classwork4 import (
    adjacent_pairs_with_sum_limit,
    adjacent_values_with_sum_limit,
    average_numbers,
    collect_numbers,
    collect_numbers_with_length,
    count_symbol,
    even_index_values_reversed,
    group_rows_by_row_number,
    group_rows_fixed_size,
    non_negative_numbers_reversed,
    parse_number,
    split_even_odd,
    sublist_by_indexes,
    sum_even_indexes_product_odd_indexes,
    sum_of_squares,
)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("10", 10),
        ("-3", -3),
        ("2.5", 2.5),
        (" 4 ", 4),
        ("abc", None),
        ("", None),
        ("nan", None),
        (True, None),
    ],
)
def test_parse_number_accepts_finite_numeric_values_only(value: object, expected):
    assert parse_number(value) == expected


def test_collect_numbers_ignores_invalid_values_and_stops_at_sentinel():
    assert collect_numbers(["1", "x", "2.5", "s", "4"]) == [1, 2.5]


def test_collect_numbers_with_length_returns_list_and_count():
    assert collect_numbers_with_length(["1", "no", "2", "3", "s"]) == ([1, 2, 3], 3)


@pytest.mark.parametrize(
    ("symbol", "expected"),
    [
        ("a", 3),
        ("b", 3),
        ("j", 2),
        ("z", 0),
    ],
)
def test_count_symbol_uses_fixed_course_list(symbol: str, expected: int):
    assert count_symbol(symbol) == expected


def test_split_even_odd_ignores_non_numeric_and_decimal_values():
    assert split_even_odd(["1", "2", "3", "bad", "4.5", "-4", "s"]) == ([2, -4], [1, 3])


def test_average_numbers_returns_arithmetic_average():
    assert average_numbers(["1", "x", "2", "3", "s"]) == 2


def test_average_numbers_returns_none_when_no_numbers_entered():
    assert average_numbers(["bad", "s"]) is None


def test_even_index_values_reversed_returns_even_indexed_numbers_backwards():
    assert even_index_values_reversed(
        ["10", "20", "30", "40", "50", "s"],
    ) == [50, 30, 10]


def test_sum_of_squares_returns_sum_for_entered_numbers():
    assert sum_of_squares(["2", "-3", "bad", "4", "s"]) == 29


def test_adjacent_pairs_with_sum_limit_matches_course_example():
    values = ["1", "3", "4", "6", "7", "11", "1", "9", "1", "2", "s"]

    assert adjacent_pairs_with_sum_limit(values, 10) == [
        (1, 3),
        (3, 4),
        (4, 6),
        (1, 9),
        (9, 1),
        (1, 2),
    ]


def test_adjacent_values_with_sum_limit_matches_flattened_course_output():
    values = ["1", "3", "4", "6", "7", "11", "1", "9", "1", "2", "s"]

    assert adjacent_values_with_sum_limit(values, 10) == [1, 3, 4, 6, 1, 9, 1, 2]


def test_adjacent_pairs_with_sum_limit_returns_empty_list_when_no_pairs_match():
    assert adjacent_pairs_with_sum_limit(["8", "9", "10", "s"], 5) == []


def test_sublist_by_indexes_returns_inclusive_range():
    assert sublist_by_indexes(["5", "6", "7", "8", "9", "s"], 1, 3) == [6, 7, 8]


@pytest.mark.parametrize(
    ("start", "end"),
    [
        (-1, 2),
        (3, 2),
        (1.5, 2),
    ],
)
def test_sublist_by_indexes_rejects_invalid_indexes(start, end):
    with pytest.raises(ValueError):
        sublist_by_indexes(["1", "2", "3", "s"], start, end)


def test_non_negative_numbers_reversed_ignores_negative_values():
    assert non_negative_numbers_reversed(["1", "-2", "3", "0", "-4", "s"]) == [0, 3, 1]


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        (["1", "2", "3", "4", "s"], (4, 8)),
        (["5", "s"], (5, 1)),
        (["s"], (0, 1)),
    ],
)
def test_sum_even_indexes_product_odd_indexes(
    values: list[str],
    expected: tuple[int, int],
):
    assert sum_even_indexes_product_odd_indexes(values) == expected


def test_group_rows_fixed_size_matches_course_example():
    values = [
        "1",
        "2",
        "4",
        "2",
        "3",
        "1",
        "6",
        "4",
        "7",
        "8",
        "3",
        "11",
        "32",
        "12",
        "3",
        "33",
        "21",
        "17",
        "s",
    ]

    assert group_rows_fixed_size(values) == [
        [1, 2, 4],
        [2, 3, 1],
        [6, 4, 7],
        [8, 3, 11],
        [32, 12, 3],
        [33, 21, 17],
    ]


def test_group_rows_fixed_size_keeps_short_last_row():
    assert group_rows_fixed_size(["1", "2", "4", "2", "3", "s"]) == [[1, 2, 4], [2, 3]]


def test_group_rows_fixed_size_rejects_non_positive_row_size():
    with pytest.raises(ValueError):
        group_rows_fixed_size(["1", "2", "s"], 0)


def test_group_rows_by_row_number_matches_course_example_input():
    values = [
        "1",
        "13",
        "12",
        "9",
        "7",
        "1",
        "2",
        "4",
        "5",
        "3",
        "1",
        "2",
        "3",
        "11",
        "7",
        "6",
        "14",
        "15",
        "12",
        "3",
        "s",
    ]

    assert group_rows_by_row_number(values) == [
        [1],
        [13, 12],
        [9, 7, 1],
        [2, 4, 5, 3],
        [1, 2, 3, 11, 7],
        [6, 14, 15, 12, 3],
    ]


def test_group_rows_by_row_number_ignores_invalid_values():
    assert group_rows_by_row_number(["1", "x", "2", "3", "4", "s"]) == [
        [1],
        [2, 3],
        [4],
    ]

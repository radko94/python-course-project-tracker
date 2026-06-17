import pytest

from homeworks.controlflow import (
    consecutive_numbers_with_pair_sum_at_most,
    count_divisible_by_3_to,
    count_negative_divisible_by_7_to,
    days_in_month,
    divisibility_by_2_3_7,
    draw_hollow_square,
    draw_hollow_triangle,
    multiplication_table_to_10,
    multiplication_table_to_20,
    positive_numbers_with_square_less_than,
    product_from_10_to,
    product_odd_in_interval,
    product_previous_over_next,
    solve_quadratic_equation,
    sum_even_in_interval,
    sum_positive_to,
    sum_square_minus_one_over_square_plus_one,
    sum_square_over_next,
    sum_squares,
)


@pytest.mark.parametrize(
    ("month", "expected"),
    [
        (1, 31),
        (2, 28),
        (4, 30),
        (12, 31),
    ],
)
def test_days_in_month_returns_course_month_lengths(month: int, expected: int):
    assert days_in_month(month) == expected


@pytest.mark.parametrize("month", [0, 13])
def test_days_in_month_rejects_month_outside_interval(month: int):
    with pytest.raises(ValueError, match="1 to 12"):
        days_in_month(month)


def test_multiplication_table_to_10_returns_expected_lines():
    assert multiplication_table_to_10(3) == [
        "3 x 1 = 3",
        "3 x 2 = 6",
        "3 x 3 = 9",
        "3 x 4 = 12",
        "3 x 5 = 15",
        "3 x 6 = 18",
        "3 x 7 = 21",
        "3 x 8 = 24",
        "3 x 9 = 27",
        "3 x 10 = 30",
    ]


@pytest.mark.parametrize("number", [0, 10])
def test_multiplication_table_to_10_rejects_numbers_outside_interval(number: int):
    with pytest.raises(ValueError, match="1 to 9"):
        multiplication_table_to_10(number)


def test_solve_quadratic_equation_with_two_real_roots():
    message, roots = solve_quadratic_equation(1, -3, 2)

    assert message == "two real roots"
    assert roots == (2, 1)


def test_solve_quadratic_equation_with_one_real_root():
    message, roots = solve_quadratic_equation(1, 2, 1)

    assert message == "one real root"
    assert roots == (-1,)


def test_solve_quadratic_equation_with_two_complex_roots():
    message, roots = solve_quadratic_equation(1, 0, 1)

    assert message == "two complex roots"
    assert roots == (1j, -1j)


def test_solve_quadratic_equation_rejects_zero_a_coefficient():
    with pytest.raises(ValueError, match="must not be zero"):
        solve_quadratic_equation(0, 2, 1)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (42, "divisible by 2, 3 and 7"),
        (84, "divisible by 2, 3 and 7"),
        (21, "not divisible by 2, 3 and 7"),
    ],
)
def test_divisibility_by_2_3_7_returns_message(number: int, expected: str):
    assert divisibility_by_2_3_7(number) == expected


def test_divisibility_by_2_3_7_rejects_non_positive_number():
    with pytest.raises(ValueError, match="positive integer"):
        divisibility_by_2_3_7(0)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (1, 1),
        (5, 15),
    ],
)
def test_sum_positive_to_returns_sum_from_zero_to_number(number: int, expected: int):
    assert sum_positive_to(number) == expected


def test_multiplication_table_to_20_returns_expected_boundary_lines():
    table = multiplication_table_to_20(2)

    assert table[0] == "2 x 1 = 2"
    assert table[-1] == "2 x 20 = 40"
    assert len(table) == 20


def test_product_from_10_to_multiplies_inclusive_range():
    assert product_from_10_to(12) == 10 * 11 * 12


@pytest.mark.parametrize("number", [9, 10])
def test_product_from_10_to_rejects_values_not_greater_than_10(number: int):
    with pytest.raises(ValueError, match="greater than 10"):
        product_from_10_to(number)


@pytest.mark.parametrize(
    ("start", "end", "expected"),
    [
        (1, 6, 12),
        (2, 2, None),
    ],
)
def test_sum_even_in_interval_returns_sum_or_rejects_equal_values(start, end, expected):
    if expected is None:
        with pytest.raises(ValueError, match="smaller than end"):
            sum_even_in_interval(start, end)
    else:
        assert sum_even_in_interval(start, end) == expected


@pytest.mark.parametrize(
    ("start", "end", "expected"),
    [
        (1, 6, 15),
        (2, 4, 3),
        (2, 2, None),
    ],
)
def test_product_odd_in_interval_returns_product_or_rejects_equal_values(start, end, expected):
    if expected is None:
        with pytest.raises(ValueError, match="smaller than end"):
            product_odd_in_interval(start, end)
    else:
        assert product_odd_in_interval(start, end) == expected


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (1, 0),
        (3, 1),
        (10, 3),
    ],
)
def test_count_divisible_by_3_to_counts_numbers_not_values(number: int, expected: int):
    assert count_divisible_by_3_to(number) == expected


@pytest.mark.parametrize(
    ("function", "number", "expected"),
    [
        (sum_squares, 3, 14),
        (sum_square_over_next, 2, pytest.approx(1 / 2 + 4 / 3)),
        (sum_square_minus_one_over_square_plus_one, 2, pytest.approx(3 / 5)),
        (product_previous_over_next, 4, 0),
    ],
)
def test_formula_tasks_compute_expected_values(function, number, expected):
    assert function(number) == expected


@pytest.mark.parametrize(
    "function",
    [
        sum_positive_to,
        multiplication_table_to_20,
        count_divisible_by_3_to,
        sum_squares,
        sum_square_over_next,
        sum_square_minus_one_over_square_plus_one,
        product_previous_over_next,
        positive_numbers_with_square_less_than,
        consecutive_numbers_with_pair_sum_at_most,
    ],
)
def test_positive_integer_loop_tasks_reject_zero(function):
    with pytest.raises(ValueError, match="positive integer"):
        function(0)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (-1, 0),
        (-7, 1),
        (-15, 2),
    ],
)
def test_count_negative_divisible_by_7_to_counts_negative_interval(number: int, expected: int):
    assert count_negative_divisible_by_7_to(number) == expected


def test_count_negative_divisible_by_7_to_rejects_non_negative_number():
    with pytest.raises(ValueError, match="negative integer"):
        count_negative_divisible_by_7_to(0)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (1, []),
        (17, [1, 2, 3, 4]),
    ],
)
def test_positive_numbers_with_square_less_than_returns_matching_numbers(number, expected):
    assert positive_numbers_with_square_less_than(number) == expected


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (1, []),
        (3, [1, 2]),
        (17, [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ],
)
def test_consecutive_numbers_with_pair_sum_at_most_matches_course_example(number, expected):
    assert consecutive_numbers_with_pair_sum_at_most(number) == expected


@pytest.mark.parametrize(
    ("rows", "expected"),
    [
        (1, ["*"]),
        (5, ["*", "**", "* *", "*  *", "*****"]),
    ],
)
def test_draw_hollow_triangle_returns_lines(rows: int, expected: list[str]):
    assert draw_hollow_triangle(rows, "*") == expected


@pytest.mark.parametrize(
    ("size", "expected"),
    [
        (1, ["*"]),
        (4, ["****", "*  *", "*  *", "****"]),
    ],
)
def test_draw_hollow_square_returns_lines(size: int, expected: list[str]):
    assert draw_hollow_square(size, "*") == expected


@pytest.mark.parametrize("function", [draw_hollow_triangle, draw_hollow_square])
def test_drawing_functions_reject_empty_symbol(function):
    with pytest.raises(ValueError, match="must not be empty"):
        function(3, "")

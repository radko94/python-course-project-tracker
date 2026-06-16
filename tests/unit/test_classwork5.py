import pytest

from homeworks.classwork5 import (
    DELIVERY_PRICE,
    ROOM_BED_PRICE,
    area,
    calcPrice,
    calculate_food_order_price,
    calculate_trip_price,
    checkAverage,
    checkP,
    crypt,
    distance,
    makeEquation,
    make_equation_string,
    print_food_order_price,
    printEmployee,
    series,
)


@pytest.mark.parametrize(
    ("side", "height", "expected"),
    [
        (10, 5, 25),
        (0, 5, 0),
        (-1, 5, -1),
        (4, -2, -1),
    ],
)
def test_area_returns_triangle_area_or_minus_one(side: float, height: float, expected: float):
    assert area(side, height) == expected


def test_distance_returns_euclidean_distance():
    assert distance(0, 0, 3, 4) == 5


def test_distance_with_same_point_returns_zero():
    assert distance(-2, 3, -2, 3) == 0


def test_print_employee_with_valid_age_prints_expected_format(capsys):
    printEmployee("Ivan", "Ivanov", 34, "Manager")

    assert capsys.readouterr().out == (
        "Name: Ivan Ivanov\n"
        "Age: 34\n"
        "Position: Manager\n"
    )


def test_print_employee_with_negative_age_prints_error(capsys):
    printEmployee("Ivan", "Ivanov", -1, "Manager")

    assert capsys.readouterr().out == "Error: age cannot be negative\n"


def test_calculate_trip_price_uses_fixed_bed_price_and_two_way_ticket():
    assert calculate_trip_price(days=2, beds=3, ticket=20) == ROOM_BED_PRICE * 3 * 2 + 40


def test_calc_price_with_three_arguments_returns_trip_price():
    assert calcPrice(2, 3, 20) == ROOM_BED_PRICE * 3 * 2 + 40


def test_calculate_food_order_price_includes_delivery():
    assert calculate_food_order_price(10, 2, 3, 4) == 20 + 12 + DELIVERY_PRICE


def test_print_food_order_price_prints_total(capsys):
    print_food_order_price(10, 2, 3, 4)

    assert capsys.readouterr().out == f"{20 + 12 + DELIVERY_PRICE}\n"


@pytest.mark.parametrize(
    "values",
    [
        (-10, 2, 3, 4),
        (10, -2, 3, 4),
        (10, 2, -3, 4),
        (10, 2, 3, -4),
    ],
)
def test_print_food_order_price_with_negative_value_prints_error(values, capsys):
    print_food_order_price(*values)

    assert capsys.readouterr().out == "Error: invalid negative value\n"


def test_calc_price_with_four_arguments_prints_food_order_price(capsys):
    assert calcPrice(10, 2, 3, 4) is None

    assert capsys.readouterr().out == f"{20 + 12 + DELIVERY_PRICE}\n"


def test_calc_price_with_wrong_argument_count_raises_type_error():
    with pytest.raises(TypeError, match="calcPrice expects"):
        calcPrice(1, 2)


@pytest.mark.parametrize(
    ("p", "q", "expected"),
    [
        (2, 3, "x^2 - 5x + 6 = 0"),
        (-2, 3, "x^2 - 1x - 6 = 0"),
        (-2, -3, "x^2 + 5x + 6 = 0"),
    ],
)
def test_make_equation_string_uses_vieta_formula(p: float, q: float, expected: str):
    assert make_equation_string(p, q) == expected


def test_make_equation_prints_equation(capsys):
    makeEquation(2, 3)

    assert capsys.readouterr().out == "x^2 - 5x + 6 = 0\n"


@pytest.mark.parametrize(
    ("a", "b", "c", "expected"),
    [
        (3, 4, 5, True),
        (5, 12, 13, True),
        (1, 2, 3, False),
        (5, 4, 3, False),
    ],
)
def test_check_p_returns_whether_numbers_form_pythagorean_triple(a, b, c, expected):
    assert checkP(a, b, c) is expected


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ([1, 2, 3], [2, 2, 2], True),
        ([1, 2], [3, 4], False),
        ([], [1, 2], False),
        ([1, 2], [], False),
    ],
)
def test_check_average_compares_arithmetic_averages(first, second, expected):
    assert checkAverage(first, second) is expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("abcd", "cdef"),
        ("", ""),
        ("Python", "R{vjqp"),
    ],
)
def test_crypt_shifts_each_character_by_two(value: str, expected: str):
    assert crypt(value) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, 1),
        (2, 1),
        (3, 1),
        (4, 3),
        (5, 5),
        (6, 9),
        (7, 17),
        (10, 105),
    ],
)
def test_series_returns_nth_recursive_series_value(n: int, expected: int):
    assert series(n) == expected


def test_series_with_non_positive_n_raises_value_error():
    with pytest.raises(ValueError, match="positive integer"):
        series(0)

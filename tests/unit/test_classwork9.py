from datetime import date, time
from random import Random

import pytest

from homeworks.classwork9 import (
    COLA_PRICE,
    GUESS_CORRECT,
    GUESS_SECRET_IS_GREATER,
    GUESS_SECRET_IS_SMALLER,
    PIZZA_PRICE,
    add_two_course_months,
    calculate_pizza_delivery,
    check_guess,
    date_difference,
    day_of_year,
    days_in_month,
    generate_cows_bulls_secret,
    generate_guess_secret,
    is_cows_bulls_game_over,
    is_game_over,
    is_leap_year,
    is_valid_cows_bulls_number,
    score_cows_and_bulls,
    time_until_midnight,
)


@pytest.mark.parametrize(
    ("year", "expected"),
    [
        (2024, True),
        (2023, False),
        (1900, False),
        (2000, True),
    ],
)
def test_is_leap_year_returns_expected_result(year: int, expected: bool):
    assert is_leap_year(year) is expected


@pytest.mark.parametrize(
    ("month", "year", "expected"),
    [
        (1, None, 31),
        (2, None, 28),
        (2, 2024, 29),
        (4, 2024, 30),
    ],
)
def test_days_in_month_returns_month_length(month: int, year: int | None, expected: int):
    assert days_in_month(month, year) == expected


def test_days_in_month_with_invalid_month_raises_value_error():
    with pytest.raises(ValueError, match="month"):
        days_in_month(13)


@pytest.mark.parametrize(
    ("day", "month", "year", "expected"),
    [
        (1, 1, None, 1),
        (1, 3, None, 60),
        (31, 12, None, 365),
        (1, 3, 2024, 61),
    ],
)
def test_day_of_year_returns_ordinal_day(day: int, month: int, year: int | None, expected: int):
    assert day_of_year(day, month, year) == expected


def test_day_of_year_with_invalid_day_raises_value_error():
    with pytest.raises(ValueError, match="day"):
        day_of_year(31, 4)


@pytest.mark.parametrize(
    ("first_date", "second_date", "expected"),
    [
        (date(2000, 1, 1), date(2023, 1, 1), (23, 0, 0)),
        (date(2000, 5, 15), date(2023, 8, 20), (23, 3, 5)),
        (date(2023, 8, 20), date(2000, 5, 15), (23, 3, 5)),
        (date(2024, 2, 29), date(2025, 3, 1), (1, 0, 1)),
    ],
)
def test_date_difference_returns_absolute_years_months_days(first_date, second_date, expected):
    assert date_difference(first_date, second_date) == expected


def test_add_two_course_months_adds_exactly_sixty_days():
    assert add_two_course_months(date(2024, 1, 31)) == date(2024, 3, 31)


@pytest.mark.parametrize(
    ("hour", "minute", "expected"),
    [
        (23, 30, (0, 30)),
        (12, 15, (11, 45)),
        (0, 0, (24, 0)),
        (23, 59, (0, 1)),
    ],
)
def test_time_until_midnight_returns_remaining_hours_and_minutes(hour, minute, expected):
    assert time_until_midnight(hour, minute) == expected


@pytest.mark.parametrize(
    ("hour", "minute"),
    [
        (-1, 0),
        (24, 0),
        (10, -1),
        (10, 60),
    ],
)
def test_time_until_midnight_with_invalid_input_raises_value_error(hour: int, minute: int):
    with pytest.raises(ValueError):
        time_until_midnight(hour, minute)


def test_calculate_pizza_delivery_returns_total_and_time_two_hours_later():
    price, delivery_time = calculate_pizza_delivery(2, 3, time(18, 20))

    assert price == 2 * PIZZA_PRICE + 3 * COLA_PRICE
    assert delivery_time == time(20, 20)


def test_calculate_pizza_delivery_wraps_after_midnight():
    assert calculate_pizza_delivery(1, 0, time(23, 30))[1] == time(1, 30)


@pytest.mark.parametrize(
    ("pizza_count", "cola_count"),
    [
        (-1, 0),
        (0, -1),
    ],
)
def test_calculate_pizza_delivery_with_negative_count_raises_value_error(pizza_count, cola_count):
    with pytest.raises(ValueError, match="cannot be negative"):
        calculate_pizza_delivery(pizza_count, cola_count, time(12, 0))


def test_generate_guess_secret_uses_injected_random_generator():
    assert generate_guess_secret(Random(1)) == 17


@pytest.mark.parametrize(
    ("secret", "guess", "expected"),
    [
        (50, 25, GUESS_SECRET_IS_GREATER),
        (50, 75, GUESS_SECRET_IS_SMALLER),
        (50, 50, GUESS_CORRECT),
    ],
)
def test_check_guess_returns_feedback(secret: int, guess: int, expected: str):
    assert check_guess(secret, guess) == expected


def test_check_guess_with_out_of_range_value_raises_value_error():
    with pytest.raises(ValueError, match="between 0 and 100"):
        check_guess(101, 50)


@pytest.mark.parametrize(
    ("attempts_used", "is_correct", "expected"),
    [
        (1, True, True),
        (9, False, False),
        (10, False, True),
    ],
)
def test_is_game_over_respects_win_and_attempt_limit(attempts_used, is_correct, expected):
    assert is_game_over(attempts_used, is_correct) is expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("1234", True),
        ("0123", False),
        ("1123", False),
        ("123", False),
        ("abcd", False),
    ],
)
def test_is_valid_cows_bulls_number_checks_four_unique_digits(value: str, expected: bool):
    assert is_valid_cows_bulls_number(value) is expected


def test_generate_cows_bulls_secret_uses_injected_random_generator():
    secret = generate_cows_bulls_secret(Random(2))

    assert secret == "1293"
    assert is_valid_cows_bulls_number(secret)


@pytest.mark.parametrize(
    ("secret", "guess", "expected"),
    [
        ("1234", "1234", (0, 4)),
        ("1234", "4321", (4, 0)),
        ("1234", "1243", (2, 2)),
        ("1234", "5678", (0, 0)),
    ],
)
def test_score_cows_and_bulls_returns_cows_then_bulls(
    secret: str,
    guess: str,
    expected: tuple[int, int],
):
    assert score_cows_and_bulls(secret, guess) == expected


@pytest.mark.parametrize(
    ("secret", "guess"),
    [
        ("1123", "1234"),
        ("1234", "0123"),
    ],
)
def test_score_cows_and_bulls_with_invalid_number_raises_value_error(secret: str, guess: str):
    with pytest.raises(ValueError, match="4-digit"):
        score_cows_and_bulls(secret, guess)


@pytest.mark.parametrize(
    ("attempts_used", "bulls", "expected"),
    [
        (1, 4, True),
        (9, 2, False),
        (10, 2, True),
    ],
)
def test_is_cows_bulls_game_over_respects_win_and_attempt_limit(
    attempts_used,
    bulls,
    expected,
):
    assert is_cows_bulls_game_over(attempts_used, bulls) is expected

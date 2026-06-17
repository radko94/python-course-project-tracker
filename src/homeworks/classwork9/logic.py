"""Pure functions for the classwork 9 date, time, order, and game tasks."""

import random
from datetime import date, datetime, time, timedelta
from random import Random

PIZZA_PRICE = 12.0
COLA_PRICE = 2.5
GUESS_GAME_MAX_ATTEMPTS = 10
COWS_BULLS_MAX_ATTEMPTS = 10

GUESS_CORRECT = "correct"
GUESS_SECRET_IS_GREATER = "secret is greater"
GUESS_SECRET_IS_SMALLER = "secret is smaller"


def is_leap_year(year: int) -> bool:
    """Return True when the given year is a leap year."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(month: int, year: int | None = None) -> int:
    """Return the number of days in a month.

    When year is omitted, February is treated as 28 days because the first
    course task asks only for day and month.
    """
    if month < 1 or month > 12:
        raise ValueError("month must be between 1 and 12")

    month_lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and year is not None and is_leap_year(year):
        return 29
    return month_lengths[month - 1]


def day_of_year(day: int, month: int, year: int | None = None) -> int:
    """Return the ordinal day in the year for a given day and month."""
    if day < 1 or day > days_in_month(month, year):
        raise ValueError("day is not valid for the given month")

    return sum(days_in_month(current_month, year) for current_month in range(1, month)) + day


def _add_calendar_months(start_date: date, months: int) -> date:
    target_month_index = start_date.month - 1 + months
    target_year = start_date.year + target_month_index // 12
    target_month = target_month_index % 12 + 1
    target_day = min(start_date.day, days_in_month(target_month, target_year))
    return date(target_year, target_month, target_day)


def _add_calendar_years(start_date: date, years: int) -> date:
    target_year = start_date.year + years
    target_day = min(start_date.day, days_in_month(start_date.month, target_year))
    return date(target_year, start_date.month, target_day)


def date_difference(first_date: date, second_date: date) -> tuple[int, int, int]:
    """Return the absolute difference between two dates as years, months, days."""
    start_date = min(first_date, second_date)
    end_date = max(first_date, second_date)

    years = end_date.year - start_date.year
    if _add_calendar_years(start_date, years) > end_date:
        years -= 1

    after_years = _add_calendar_years(start_date, years)

    months = 0
    while _add_calendar_months(after_years, months + 1) <= end_date:
        months += 1

    after_months = _add_calendar_months(after_years, months)
    days = (end_date - after_months).days
    return years, months, days


def add_two_course_months(start_date: date) -> date:
    """Return the date after two course months, counted as exactly 60 days."""
    return start_date + timedelta(days=60)


def time_until_midnight(hour: int, minute: int) -> tuple[int, int]:
    """Return how many hours and minutes remain until the next midnight."""
    if hour < 0 or hour > 23:
        raise ValueError("hour must be between 0 and 23")
    if minute < 0 or minute > 59:
        raise ValueError("minute must be between 0 and 59")

    minutes_until_midnight = 24 * 60 - (hour * 60 + minute)
    return divmod(minutes_until_midnight, 60)


def calculate_pizza_delivery(
    pizza_count: int,
    cola_count: int,
    order_time: time,
    pizza_price: float = PIZZA_PRICE,
    cola_price: float = COLA_PRICE,
) -> tuple[float, time]:
    """Return order price and delivery time, two hours after order_time."""
    if pizza_count < 0 or cola_count < 0:
        raise ValueError("pizza and cola counts cannot be negative")
    if pizza_price < 0 or cola_price < 0:
        raise ValueError("prices cannot be negative")

    total_price = pizza_count * pizza_price + cola_count * cola_price
    delivery_datetime = datetime.combine(date(2000, 1, 1), order_time) + timedelta(hours=2)
    return total_price, delivery_datetime.time()


def generate_guess_secret(rng: Random | None = None) -> int:
    """Return a random secret number for Guess the Number."""
    if rng is None:
        return random.randint(0, 100)
    return rng.randint(0, 100)


def check_guess(secret: int, guess: int) -> str:
    """Return whether the secret number is greater, smaller, or guessed."""
    if secret < 0 or secret > 100 or guess < 0 or guess > 100:
        raise ValueError("secret and guess must be between 0 and 100")

    if guess < secret:
        return GUESS_SECRET_IS_GREATER
    if guess > secret:
        return GUESS_SECRET_IS_SMALLER
    return GUESS_CORRECT


def is_game_over(
    attempts_used: int,
    is_correct: bool,
    max_attempts: int = GUESS_GAME_MAX_ATTEMPTS,
) -> bool:
    """Return True when the player has won or used all allowed attempts."""
    if attempts_used < 0:
        raise ValueError("attempts_used cannot be negative")
    if max_attempts < 1:
        raise ValueError("max_attempts must be positive")

    return is_correct or attempts_used >= max_attempts


def is_valid_cows_bulls_number(value: str) -> bool:
    """Return True for a 4-digit number with no repeated digits."""
    return len(value) == 4 and value.isdigit() and value[0] != "0" and len(set(value)) == 4


def generate_cows_bulls_secret(rng: Random | None = None) -> str:
    """Return a random 4-digit Cows and Bulls secret with unique digits."""
    if rng is None:
        first_digit = random.choice("123456789")
        other_digits = [digit for digit in "0123456789" if digit != first_digit]
        return first_digit + "".join(random.sample(other_digits, 3))

    first_digit = rng.choice("123456789")
    other_digits = [digit for digit in "0123456789" if digit != first_digit]
    return first_digit + "".join(rng.sample(other_digits, 3))


def score_cows_and_bulls(secret: str, guess: str) -> tuple[int, int]:
    """Return cows and bulls for a Cows and Bulls guess."""
    if not is_valid_cows_bulls_number(secret):
        raise ValueError("secret must be a 4-digit number with unique digits")
    if not is_valid_cows_bulls_number(guess):
        raise ValueError("guess must be a 4-digit number with unique digits")

    bulls = sum(
        secret_digit == guess_digit
        for secret_digit, guess_digit in zip(secret, guess, strict=True)
    )
    cows = len(set(secret) & set(guess)) - bulls
    return cows, bulls


def is_cows_bulls_game_over(
    attempts_used: int,
    bulls: int,
    max_attempts: int = COWS_BULLS_MAX_ATTEMPTS,
) -> bool:
    """Return True when the Cows and Bulls game is won or attempts are used."""
    if attempts_used < 0:
        raise ValueError("attempts_used cannot be negative")
    if max_attempts < 1:
        raise ValueError("max_attempts must be positive")

    return bulls == 4 or attempts_used >= max_attempts

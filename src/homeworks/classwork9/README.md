# Classwork 9

## Source

Original file: `resources/course_homeworks/classwork9.docx`

Topic: date and time calculations, simple order pricing, random games, loops,
and conditionals.

## What This Solves

This package implements the seven classwork 9 tasks as pure functions:

```text
day_of_year(day, month, year=None)
date_difference(first_date, second_date)
add_two_course_months(start_date)
time_until_midnight(hour, minute)
calculate_pizza_delivery(pizza_count, cola_count, order_time)
generate_guess_secret(rng=None)
check_guess(secret, guess)
is_game_over(attempts_used, is_correct)
generate_cows_bulls_secret(rng=None)
score_cows_and_bulls(secret, guess)
is_cows_bulls_game_over(attempts_used, bulls)
```

## Expected Input and Output

The functions accept already parsed Python values instead of reading from
`input()`:

```text
dates -> datetime.date
times -> datetime.time or hour/minute integers
counts -> integers
game guesses -> integers or strings, depending on the game
```

The functions return calculated values instead of printing them. This keeps the
logic testable and allows a console wrapper to be added later without changing
the calculations.

## Assumptions

Task 1 asks only for day and month, so `day_of_year()` treats February as 28
days unless a year is provided.

Task 2 is implemented as an absolute calendar difference in years, months, and
days.

Task 3 follows the course simplification exactly: two months are counted as
60 days.

Task 4 returns the time until the next midnight. At `00:00`, the next midnight
is treated as 24 hours away.

Task 5 allows choosing prices, so pizza costs `12.0` and cola costs `2.5`.
Delivery time is exactly two hours after the order time.

The random game helpers accept a seeded `random.Random` object so tests can be
deterministic.

## Tests

Run the classwork 9 unit tests:

```bash
python -m pytest tests/unit/test_classwork9.py
```

Run coverage for the implementation:

```bash
python -m coverage run --source=src/homeworks/classwork9 -m pytest tests/unit/test_classwork9.py
python -m coverage report --fail-under=80
```

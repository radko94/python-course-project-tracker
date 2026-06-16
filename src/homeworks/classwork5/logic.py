"""Solutions for classwork 5 function exercises.

The original homework asks for simple functions. Some required names use
camelCase because they come from the course statement, so they are preserved
as public wrappers.
"""

from math import isclose, sqrt
from typing import overload

ROOM_BED_PRICE = 30.0
DELIVERY_PRICE = 5.0
INVALID_ORDER_MESSAGE = "Error: invalid negative value"


def area(a: float, h: float) -> float:
    """Return the area of a triangle or -1 for negative input."""
    if a < 0 or h < 0:
        return -1
    return a * h / 2


def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Return the distance between two points in a coordinate system."""
    return sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def printEmployee(fname: str, lname: str, age: int, position: str) -> None:
    """Print employee data in the format required by the course task."""
    if age < 0:
        print("Error: age cannot be negative")
        return

    print(f"Name: {fname} {lname}")
    print(f"Age: {age}")
    print(f"Position: {position}")


def calculate_trip_price(days: int, beds: int, ticket: float) -> float:
    """Return trip price using a fixed bed price and a two-way ticket."""
    return ROOM_BED_PRICE * beds * days + 2 * ticket


def calculate_food_order_price(
    pizza_price: float,
    pizza_amount: int,
    drink_price: float,
    drinks_amount: int,
) -> float:
    """Return food order price including fixed delivery."""
    return pizza_price * pizza_amount + drink_price * drinks_amount + DELIVERY_PRICE


def print_food_order_price(
    pizza_price: float,
    pizza_amount: int,
    drink_price: float,
    drinks_amount: int,
) -> None:
    """Print food order price or an error for negative prices/amounts."""
    values = (pizza_price, pizza_amount, drink_price, drinks_amount)
    if any(value < 0 for value in values):
        print(INVALID_ORDER_MESSAGE)
        return

    print(calculate_food_order_price(pizza_price, pizza_amount, drink_price, drinks_amount))


@overload
def calcPrice(days: int, beds: int, ticket: float) -> float: ...


@overload
def calcPrice(
    pizza_price: float,
    pizza_amount: int,
    drink_price: float,
    drinks_amount: int,
) -> None: ...


def calcPrice(*args: float) -> float | None:
    """Course-compatible dispatcher for the two required calcPrice tasks."""
    if len(args) == 3:
        days, beds, ticket = args
        return calculate_trip_price(int(days), int(beds), ticket)

    if len(args) == 4:
        pizza_price, pizza_amount, drink_price, drinks_amount = args
        print_food_order_price(pizza_price, int(pizza_amount), drink_price, int(drinks_amount))
        return None

    raise TypeError("calcPrice expects 3 arguments for trip price or 4 for food order")


def _signed_term(value: float) -> str:
    if value < 0:
        return f"- {abs(value):g}"
    return f"+ {value:g}"


def make_equation_string(p: float, q: float) -> str:
    """Return the quadratic equation whose roots are p and q."""
    x_coefficient = -(p + q)
    constant = p * q
    return f"x^2 {_signed_term(x_coefficient)}x {_signed_term(constant)} = 0"


def makeEquation(p: float, q: float) -> None:
    """Print the quadratic equation whose roots are p and q."""
    print(make_equation_string(p, q))


def checkP(a: float, b: float, c: float) -> bool:
    """Return True if a, b, c form a Pythagorean triple with c as hypotenuse."""
    return isclose(c**2, a**2 + b**2)


def checkAverage(list1: list[float], list2: list[float]) -> bool:
    """Return True if two non-empty lists have equal arithmetic averages."""
    if not list1 or not list2:
        return False

    return isclose(sum(list1) / len(list1), sum(list2) / len(list2))


def crypt(string: str) -> str:
    """Return a string where each character is shifted by two code points."""
    return "".join(chr(ord(symbol) + 2) for symbol in string)


def series(n: int) -> int:
    """Return the n-th element of the recursive 1, 1, 1, 3, ... series."""
    if n <= 0:
        raise ValueError("n must be a positive integer")

    if n <= 3:
        return 1

    return series(n - 1) + series(n - 2) + series(n - 3)

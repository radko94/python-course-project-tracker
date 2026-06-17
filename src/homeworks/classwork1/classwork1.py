"""Solutions for classwork 1 arithmetic and logical expression tasks.

The original task asks students to print the value of each expression on a
separate line.  The functions below keep every expression testable while
`main()` preserves the simple console behavior.
"""

from collections.abc import Callable

ExpressionValue = int | float | bool


def arithmetic_expression_1() -> float:
    """Return the value of arithmetic expression 1."""
    return 2.15**3.1415927 + 3.756**2.134


def arithmetic_expression_2() -> float:
    """Return the value of arithmetic expression 2."""
    return 3.1415**3 - 2.71828**2


def arithmetic_expression_3() -> float:
    """Return the value of arithmetic expression 3."""
    return (2**2.65 - 1.27**6.75) / ((-2) ** 4 - 2.7**3.45)


def arithmetic_expression_4() -> float:
    """Return the value of arithmetic expression 4."""
    return (2.18**2 + 3.18**7.15) ** (2.138 - 3.1)


def arithmetic_expression_5() -> float:
    """Return the value of arithmetic expression 5."""
    return 2**-1 + (-3) ** -1


def arithmetic_expression_6() -> float:
    """Return the value of arithmetic expression 6."""
    return (-1) ** 6 + (2 / 3) ** -2


def arithmetic_expression_7() -> float:
    """Return the value of arithmetic expression 7."""
    return (8.15 * 1.41) / (2.38**7) + 6.16 ** (2.1 / 4.51)


def arithmetic_expression_8() -> float:
    """Return the value of arithmetic expression 8."""
    return 2 ** (3.15 / 3 + 3.18 / 3 + 3.21 / 3)


def arithmetic_expression_9() -> int:
    """Return the value of arithmetic expression 9."""
    return 11 % 2 + 9 % 2 + 7 % 2 + 5 % 2 + 3 % 2 + 1 % 2


def arithmetic_expression_10() -> int:
    """Return the value of arithmetic expression 10."""
    return (2 + 4) % 3 - (2 % 3 + 4 % 3)


def arithmetic_expression_11() -> int:
    """Return the value of arithmetic expression 11."""
    return 2 ** (14 % 7) + 2 ** (15 % 7) + 2 ** (16 % 7) + 2 ** (17 % 7)


def arithmetic_expression_12() -> int:
    """Return the value of arithmetic expression 12."""
    return (2**6) % 3 + (6**2) % 3


def arithmetic_expression_13() -> float:
    """Return the value of arithmetic expression 13."""
    return (2.14 * 7.11 * 13.1) / (2.14 + 7.11 + 13.1)


def arithmetic_expression_14() -> int:
    """Return the value of arithmetic expression 14."""
    return int(2.5) - int(2.1)


def arithmetic_expression_15() -> float:
    """Return the value of arithmetic expression 15."""
    return int(2.7) ** int(3.1) - 2.7**3.1


def arithmetic_expression_16() -> int:
    """Return the value of arithmetic expression 16."""
    return 2 ** int(2.1 + 3.2 + 4.3) - 2 ** (int(2.1) + int(3.2) + int(4.3))


def arithmetic_expression_17() -> float:
    """Return the value of arithmetic expression 17."""
    return (2.1 ** (2.8 + 3.3) + 3.4 ** (7.1 - 2.13)) / (4.6 * (7.1 + 2.1))


def arithmetic_expression_18() -> float:
    """Return the value of arithmetic expression 18."""
    return (1.71 ** (1.81 * 4.1) + (3 % 4) ** int(3.1 + 5.4)) / (
        2 ** (2 / 3) + (4 / 5) ** (1 / 2)
    )


def arithmetic_expression_19() -> float:
    """Return the value of arithmetic expression 19."""
    return sum(1 / (2**exponent) for exponent in range(7))


def arithmetic_expression_20() -> float:
    """Return the value of arithmetic expression 20."""
    return ((((2**3) ** 4) ** 2) ** -1)


def logical_expression_21() -> bool:
    """Return the value of logical expression 21."""
    return 1.2 + 3.5 < 3.4 + 7.1


def logical_expression_22() -> bool:
    """Return the value of logical expression 22."""
    return int(1.2) + int(3.5) < 3.4 + 7.1


def logical_expression_23() -> bool:
    """Return the value of logical expression 23."""
    return int(1.2 + 3.5) < 3.4 + 7.1


def logical_expression_24() -> bool:
    """Return the value of logical expression 24."""
    return int(7.1 * 8) <= 7.1 * 8


def logical_expression_25() -> bool:
    """Return the value of logical expression 25."""
    return 3.14 * 7.2 >= 2.72 * 7.56


def logical_expression_26() -> bool:
    """Return the value of logical expression 26."""
    return 4.11 * (2.18 + 3.1) > 18.79


def logical_expression_27() -> bool:
    """Return the value of logical expression 27."""
    return 4.156 * 2.111 == 2.078 * 4.222


def logical_expression_28() -> bool:
    """Return the value of logical expression 28."""
    return (-1) ** 2 == (3 - 2 * 2) ** 4


def logical_expression_29() -> bool:
    """Return the value of logical expression 29."""
    return (1 + 2 + 3) ** 2 == (4 - 3 - 2) ** 2


def logical_expression_30() -> bool:
    """Return the value of logical expression 30."""
    return 7 % 4 == 6 % 3


def logical_expression_31() -> bool:
    """Return the value of logical expression 31."""
    return not (True and False)


def logical_expression_32() -> bool:
    """Return the value of logical expression 32."""
    return not True and not False


def logical_expression_33() -> bool:
    """Return the value of logical expression 33."""
    return False and not (True or False)


def logical_expression_34() -> bool:
    """Return the value of logical expression 34."""
    return False and not (True or not (False or True))


def logical_expression_35() -> bool:
    """Return the value of logical expression 35."""
    return not (not False and not True)


def logical_expression_36() -> bool:
    """Return the value of logical expression 36."""
    return (True and (True or not False)) or True


def logical_expression_37() -> bool:
    """Return the value of logical expression 37."""
    return (not True or not False) or (not (True or (False and True)))


def logical_expression_38() -> bool:
    """Return the value of logical expression 38."""
    return not (True and True) or not (not True and not False)


def logical_expression_39() -> bool:
    """Return the value of logical expression 39."""
    return not (1 and False)


def logical_expression_40() -> bool:
    """Return the value of logical expression 40."""
    return not (1.2 + 3.14 < 4.12)


ARITHMETIC_EXPRESSIONS: tuple[Callable[[], int | float], ...] = (
    arithmetic_expression_1,
    arithmetic_expression_2,
    arithmetic_expression_3,
    arithmetic_expression_4,
    arithmetic_expression_5,
    arithmetic_expression_6,
    arithmetic_expression_7,
    arithmetic_expression_8,
    arithmetic_expression_9,
    arithmetic_expression_10,
    arithmetic_expression_11,
    arithmetic_expression_12,
    arithmetic_expression_13,
    arithmetic_expression_14,
    arithmetic_expression_15,
    arithmetic_expression_16,
    arithmetic_expression_17,
    arithmetic_expression_18,
    arithmetic_expression_19,
    arithmetic_expression_20,
)

LOGICAL_EXPRESSIONS: tuple[Callable[[], bool], ...] = (
    logical_expression_21,
    logical_expression_22,
    logical_expression_23,
    logical_expression_24,
    logical_expression_25,
    logical_expression_26,
    logical_expression_27,
    logical_expression_28,
    logical_expression_29,
    logical_expression_30,
    logical_expression_31,
    logical_expression_32,
    logical_expression_33,
    logical_expression_34,
    logical_expression_35,
    logical_expression_36,
    logical_expression_37,
    logical_expression_38,
    logical_expression_39,
    logical_expression_40,
)


def calculate_arithmetic_expressions() -> list[int | float]:
    """Return the values of arithmetic expressions 1 through 20."""
    return [expression() for expression in ARITHMETIC_EXPRESSIONS]


def calculate_logical_expressions() -> list[bool]:
    """Return the values of logical expressions 21 through 40."""
    return [expression() for expression in LOGICAL_EXPRESSIONS]


def calculate_all_expressions() -> list[ExpressionValue]:
    """Return the values of all 40 classwork expressions in task order."""
    return [*calculate_arithmetic_expressions(), *calculate_logical_expressions()]


def main() -> None:
    """Print each classwork expression value on a separate line."""
    for value in calculate_all_expressions():
        print(value)


if __name__ == "__main__":
    main()

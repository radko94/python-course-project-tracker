import pytest

from homeworks.classwork1 import (
    ARITHMETIC_EXPRESSIONS,
    LOGICAL_EXPRESSIONS,
    calculate_all_expressions,
    calculate_arithmetic_expressions,
    calculate_logical_expressions,
    main,
)

EXPECTED_ARITHMETIC_VALUES = [
    27.920827186959386,
    23.614487239975006,
    -0.08507354456675305,
    0.0003496618511117351,
    0.16666666666666669,
    3.2500000000000004,
    2.3581664217506018,
    9.063071082366394,
    6,
    -3,
    15,
    1,
    8.91819865771812,
    0,
    -13.738404660785836,
    0,
    12.531836970011272,
    2665.2076337477124,
    1.984375,
    5.960464477539063e-08,
]

EXPECTED_LOGICAL_VALUES = [
    True,
    True,
    True,
    True,
    True,
    True,
    True,
    True,
    False,
    False,
    True,
    False,
    False,
    False,
    True,
    True,
    True,
    True,
    True,
    True,
]


def test_arithmetic_expression_registry_has_20_tasks():
    assert len(ARITHMETIC_EXPRESSIONS) == 20


@pytest.mark.parametrize(
    ("task_index", "expected"),
    list(enumerate(EXPECTED_ARITHMETIC_VALUES, start=1)),
)
def test_each_arithmetic_expression_returns_expected_value(task_index: int, expected):
    expression = ARITHMETIC_EXPRESSIONS[task_index - 1]

    if isinstance(expected, float):
        assert expression() == pytest.approx(expected)
    else:
        assert expression() == expected


def test_calculate_arithmetic_expressions_returns_values_in_task_order():
    assert calculate_arithmetic_expressions() == pytest.approx(EXPECTED_ARITHMETIC_VALUES)


def test_logical_expression_registry_has_20_tasks():
    assert len(LOGICAL_EXPRESSIONS) == 20


@pytest.mark.parametrize(
    ("task_index", "expected"),
    list(enumerate(EXPECTED_LOGICAL_VALUES, start=21)),
)
def test_each_logical_expression_returns_expected_value(task_index: int, expected: bool):
    expression = LOGICAL_EXPRESSIONS[task_index - 21]

    assert expression() is expected


def test_calculate_logical_expressions_returns_values_in_task_order():
    assert calculate_logical_expressions() == EXPECTED_LOGICAL_VALUES


def test_calculate_all_expressions_combines_arithmetic_and_logical_values():
    values = calculate_all_expressions()

    assert len(values) == 40
    assert values[:20] == pytest.approx(EXPECTED_ARITHMETIC_VALUES)
    assert values[20:] == EXPECTED_LOGICAL_VALUES


def test_main_prints_each_expression_value_on_separate_line(capsys):
    main()

    expected_lines = [str(value) for value in calculate_all_expressions()]
    assert capsys.readouterr().out == "\n".join(expected_lines) + "\n"

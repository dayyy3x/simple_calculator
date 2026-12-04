"""Five unit tests that the CI pipeline runs for the SimpleCalculator app."""
import pytest

from simple_calculator.main import SimpleCalculator


@pytest.fixture
def calculator():
    return SimpleCalculator()


def test_add(calculator):
    assert calculator.add(4, 5, 6) == 15


def test_subtract(calculator):
    assert calculator.sub(10, 3) == 7


def test_multiply(calculator):
    assert calculator.mul(6, 4) == 24


def test_divide_by_zero_returns_infinity(calculator):
    assert calculator.div(5, 0) == float("inf")


def test_average_ignores_values_above_limit(calculator):
    assert calculator.avg([2, 5, 12, 98], ut=90) == pytest.approx(19 / 3)

import pytest

from src.calculator import Calculator

calc = Calculator()


def test_add():
    assert calc.add(2, 3) == 5


def test_subtract():
    assert calc.subtract(10, 4) == 6


def test_multiply():
    assert calc.multiply(3, 3) == 9


def test_divide():
    assert calc.divide(8, 2) == 4


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        calc.divide(4, 0)

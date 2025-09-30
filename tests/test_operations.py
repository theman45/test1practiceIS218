"""Tests for arithmetic operations."""

from src import operations


def test_add():
    """Test addition of numbers."""
    assert operations.add(2, 3) == 5
    assert operations.add(-1, 1) == 0


def test_subtract():
    """Test subtraction of numbers."""
    assert operations.subtract(5, 3) == 2
    assert operations.subtract(-1, -1) == 0


def test_multiply():
    """Test multiplication of numbers."""
    assert operations.multiply(2, 4) == 8
    assert operations.multiply(0, 5) == 0


import pytest


def test_divide():
    """Test division of numbers."""
    assert operations.divide(10, 2) == 5


def test_divide_by_zero():
    """Test division by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        operations.divide(5, 0)

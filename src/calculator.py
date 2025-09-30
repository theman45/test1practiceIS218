"""Module defining Calculator class."""

from . import operations


class Calculator:
    """Calculator class that wraps operations."""

    def add(self, a, b):
        """Return sum of two numbers."""
        return operations.add(a, b)

    def subtract(self, a, b):
        """Return difference of two numbers."""
        return operations.subtract(a, b)

    def multiply(self, a, b):
        """Return product of two numbers."""
        return operations.multiply(a, b)

    def divide(self, a, b):
        """Return quotient of two numbers, raising ValueError on divide by zero."""
        return operations.divide(a, b)

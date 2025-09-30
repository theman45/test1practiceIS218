"""Calculator class that wraps operations."""

from . import operations

class Calculator:
    """TinyTools calculator."""

    def add(self, a, b):
        return operations.add(a, b)

    def subtract(self, a, b):
        return operations.subtract(a, b)

    def multiply(self, a, b):
        return operations.multiply(a, b)

    def divide(self, a, b):
        return operations.divide(a, b)

"""Simple calculator used by the CI tests."""


class Calculator:
    """Provide arithmetic operations without external services."""

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        # Reject zero explicitly, so callers receive a clear error.
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, a, b):
        return a ** b

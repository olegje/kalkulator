"""Calculator core — basic arithmetic, power, sqrt, percentage."""

import math


class CalculatorError(Exception):
    """Raised for calculator-specific errors like division by zero."""
    pass


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise CalculatorError("Kan ikke dele på null")
    return a / b


def power(base: float, exponent: float) -> float:
    return base ** exponent


def sqrt(value: float) -> float:
    if value < 0:
        raise CalculatorError("Kan ikke ta kvadratroten av negativt tall")
    return math.sqrt(value)


def percentage(base: float, pct: float) -> float:
    return base * (pct / 100)

"""Calculator core — basic arithmetic, power, sqrt, percentage."""

import math


class CalculatorError(Exception):
    """Raised for calculator-specific errors like division by zero."""
    pass


def add(a: float, b: float) -> float:
    """Return a + b.

    Args:
        a: first operand.
        b: second operand.

    Returns:
        Sum of a and b.
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a - b.

    Args:
        a: first operand.
        b: second operand.

    Returns:
        Difference a minus b.
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Return a * b.

    Args:
        a: first operand.
        b: second operand.

    Returns:
        Product of a and b.
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Return a / b.

    Args:
        a: numerator.
        b: denominator.

    Returns:
        Quotient of a divided by b.

    Raises:
        CalculatorError: if b is zero.
    """
    if b == 0:
        raise CalculatorError("Kan ikke dele på null")
    return a / b


def power(base: float, exponent: float) -> float:
    """Return base raised to exponent (base ** exponent).

    Handles overflow by raising CalculatorError. Detects complex-number
    results (negative base with fractional exponent) and raises before
    Python returns a complex value.

    Args:
        base: the base number.
        exponent: the exponent.

    Returns:
        base ** exponent as a real float.

    Raises:
        CalculatorError: if the result is not a real number (complex),
                         or if the result overflows float.
    """
    if base < 0 and isinstance(exponent, float) and not exponent.is_integer():
        raise CalculatorError("Resultatet er ikke et reelt tall")
    try:
        result = float(base) ** float(exponent)
    except OverflowError:
        raise CalculatorError("Resultatet er for stort (overflow)")
    if isinstance(result, complex):
        raise CalculatorError("Resultatet er ikke et reelt tall")
    return result


def sqrt(value: float) -> float:
    """Return the square root of value.

    Args:
        value: non-negative number.

    Returns:
        Square root of value.

    Raises:
        CalculatorError: if value is negative.
    """
    if value < 0:
        raise CalculatorError("Kan ikke ta kvadratroten av negativt tall")
    return math.sqrt(value)


def percentage(base: float, pct: float) -> float:
    """Return pct percent of base.

    Args:
        base: the base value.
        pct: the percentage (e.g. 10 for 10%).

    Returns:
        base * (pct / 100).
    """
    return base * (pct / 100)

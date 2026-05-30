"""Tests for calculator core logic — written BEFORE implementation (TDD)."""

import pytest
import math
from calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    sqrt,
    percentage,
    CalculatorError,
)


class TestBasicOperations:
    """Addition, subtraction, multiplication, division."""

    def test_add_two_positive_numbers(self):
        assert add(2, 3) == 5

    def test_add_positive_and_negative(self):
        assert add(-5, 3) == -2

    def test_add_two_negative_numbers(self):
        assert add(-4, -7) == -11

    def test_add_with_zero(self):
        assert add(0, 5) == 5
        assert add(5, 0) == 5

    def test_add_float_numbers(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_subtract_two_positive_numbers(self):
        assert subtract(10, 3) == 7

    def test_subtract_negative_result(self):
        assert subtract(3, 10) == -7

    def test_subtract_two_negative_numbers(self):
        assert subtract(-5, -3) == -2

    def test_subtract_with_zero(self):
        assert subtract(0, 7) == -7
        assert subtract(7, 0) == 7

    def test_multiply_two_positive_numbers(self):
        assert multiply(4, 5) == 20

    def test_multiply_by_zero(self):
        assert multiply(42, 0) == 0
        assert multiply(0, 42) == 0

    def test_multiply_negative_numbers(self):
        assert multiply(-3, 4) == -12
        assert multiply(-3, -4) == 12

    def test_multiply_float_numbers(self):
        assert multiply(0.5, 2.0) == 1.0

    def test_divide_two_positive_numbers(self):
        assert divide(10, 2) == 5

    def test_divide_by_one(self):
        assert divide(7, 1) == 7

    def test_divide_zero_by_number(self):
        assert divide(0, 5) == 0

    def test_divide_result_is_float(self):
        result = divide(7, 2)
        assert result == 3.5
        assert isinstance(result, float)

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(CalculatorError, match="Kan ikke dele på null"):
            divide(5, 0)

    def test_divide_negative_numbers(self):
        assert divide(-10, 2) == -5
        assert divide(-10, -2) == 5


class TestAdvancedOperations:
    """Power, square root, percentage."""

    def test_power_positive_exponent(self):
        assert power(2, 3) == 8

    def test_power_zero_exponent(self):
        assert power(5, 0) == 1
        assert power(0, 0) == 1

    def test_power_negative_exponent(self):
        assert power(4, -1) == pytest.approx(0.25)

    def test_power_float_exponent(self):
        assert power(9, 0.5) == pytest.approx(3.0)

    def test_power_large_numbers(self):
        assert power(10, 6) == 1_000_000

    def test_sqrt_positive_number(self):
        assert sqrt(9) == 3.0

    def test_sqrt_zero(self):
        assert sqrt(0) == 0.0

    def test_sqrt_float_result(self):
        assert sqrt(2) == pytest.approx(math.sqrt(2))

    def test_sqrt_negative_raises_error(self):
        with pytest.raises(CalculatorError, match="Kan ikke ta kvadratroten av negativt tall"):
            sqrt(-4)

    def test_percentage_of_positive(self):
        assert percentage(200, 10) == 20

    def test_percentage_of_zero(self):
        assert percentage(0, 50) == 0

    def test_percentage_over_100(self):
        assert percentage(100, 150) == 150

    def test_percentage_negative_base(self):
        assert percentage(-200, 10) == -20


class TestEdgeCases:
    """Boundary conditions and edge cases."""

    def test_add_large_numbers(self):
        assert add(10**15, 10**15) == 2 * 10**15

    def test_subtract_floating_point_precision(self):
        result = subtract(0.3, 0.1)
        assert result == pytest.approx(0.2)

    def test_multiply_large_numbers(self):
        assert multiply(10**6, 10**6) == 10**12

    def test_divide_precision(self):
        result = divide(1, 3)
        assert result == pytest.approx(0.3333333333)

    def test_chain_operations(self):
        """Test that multiple operations work together correctly."""
        a = add(5, 3)       # 8
        b = multiply(a, 2)   # 16
        c = subtract(b, 6)   # 10
        d = divide(c, 2)     # 5
        assert d == 5

    def test_divide_very_small_number(self):
        result = divide(1, 0.0001)
        assert result == pytest.approx(10000)

    def test_power_base_zero(self):
        assert power(0, 5) == 0

    def test_sqrt_large_number(self):
        assert sqrt(1_000_000) == pytest.approx(1000.0)

    def test_power_negative_base_fractional_exponent_raises_error(self):
        with pytest.raises(CalculatorError, match="Resultatet er ikke et reelt tall"):
            power(-4, 0.5)

    def test_power_overflow_raises_error(self):
        with pytest.raises(CalculatorError, match="Resultatet er for stort"):
            power(10, 1000)


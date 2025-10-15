"""Unit tests for the calculator module."""

import pytest
from calculator import add, subtract, multiply, divide, power


class TestCalculator:
    """Test suite for calculator functions."""

    def test_add_positive_numbers(self):
        """Test addition with positive numbers."""
        assert add(2, 3) == 5
        assert add(10, 5) == 15

    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        assert add(-2, -3) == -5
        assert add(-10, 5) == -5

    def test_subtract(self):
        """Test subtraction."""
        assert subtract(10, 5) == 5
        assert subtract(5, 10) == -5
        assert subtract(0, 5) == -5

    def test_multiply(self):
        """Test multiplication."""
        assert multiply(3, 4) == 12
        assert multiply(-2, 5) == -10
        assert multiply(0, 100) == 0

    def test_divide(self):
        """Test division."""
        assert divide(10, 2) == 5
        assert divide(9, 3) == 3
        assert divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        """Test that division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_power(self):
        """Test power function."""
        assert power(2, 3) == 8
        assert power(5, 2) == 25
        assert power(10, 0) == 1

    def test_power_negative_exponent(self):
        """Test power with negative exponent."""
        assert power(2, -1) == 0.5
        assert power(10, -2) == 0.01


# Parametrized tests for better coverage
@pytest.mark.parametrize("a,b,expected", [
    (1, 1, 2),
    (0, 0, 0),
    (100, 200, 300),
    (-50, 50, 0),
])
def test_add_parametrized(a, b, expected):
    """Parametrized test for addition."""
    assert add(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [
    (2, 2, 4),
    (3, 3, 9),
    (5, 0, 1),
    (10, 1, 10),
])
def test_power_parametrized(a, b, expected):
    """Parametrized test for power function."""
    assert power(a, b) == expected


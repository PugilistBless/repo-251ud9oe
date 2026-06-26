"""Tests for the calculator module."""

import pytest

from src.calculator import add, divide, factorial, gcd, lcm, multiply, power, sqrt, subtract


class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -2) == -3

    def test_zero(self):
        assert add(0, 5) == 5


class TestSubtract:
    def test_basic(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2


class TestMultiply:
    def test_basic(self):
        assert multiply(3, 4) == 12

    def test_by_zero(self):
        assert multiply(5, 0) == 0


class TestDivide:
    def test_basic(self):
        assert divide(10, 2) == 5.0

    def test_division_by_zero(self):
        with pytest.raises(ValueError):
            divide(10, 0)


class TestPower:
    def test_basic(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1


class TestSqrt:
    def test_basic(self):
        assert sqrt(9) == 3.0

    def test_negative(self):
        with pytest.raises(ValueError):
            sqrt(-1)


class TestFactorial:
    def test_basic(self):
        assert factorial(5) == 120

    def test_zero(self):
        assert factorial(0) == 1

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_zero(self):
        assert lcm(0, 5) == 0

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="Arguments must be integers"):
            lcm(4.5, 6)

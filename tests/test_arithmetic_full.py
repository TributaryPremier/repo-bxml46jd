"""Full coverage tests for mathutils.arithmetic module."""

import pytest

from src.mathutils.arithmetic import (
    add,
    divide,
    factorial,
    modulo,
    multiply,
    power,
    subtract,
)


class TestAdd:
    def test_positive(self):
        assert add(2, 3) == 5

    def test_negative(self):
        assert add(-1, -1) == -2

    def test_zero(self):
        assert add(0, 0) == 0

    def test_floats(self):
        assert abs(add(1.1, 2.2) - 3.3) < 1e-10


class TestSubtract:
    def test_positive(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2


class TestMultiply:
    def test_positive(self):
        assert multiply(3, 4) == 12

    def test_by_zero(self):
        assert multiply(5, 0) == 0

    def test_negative(self):
        assert multiply(-2, 3) == -6


class TestDivide:
    def test_simple(self):
        assert divide(10, 2) == 5

    def test_float_result(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            divide(5, 0)


class TestPower:
    def test_simple(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5


class TestModulo:
    def test_simple(self):
        assert modulo(10, 3) == 1

    def test_no_remainder(self):
        assert modulo(10, 5) == 0

    def test_modulo_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            modulo(5, 0)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_large(self):
        assert factorial(10) == 3628800

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)

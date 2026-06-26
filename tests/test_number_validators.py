"""Comprehensive tests for validators.number_validators module."""

import pytest

from src.validators.number_validators import (
    clamp,
    gcd,
    is_even,
    is_negative,
    is_perfect_square,
    is_positive,
    is_prime,
    lcm,
)


class TestIsPrime:
    def test_prime_numbers(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True
        assert is_prime(13) is True
        assert is_prime(97) is True

    def test_not_prime(self):
        assert is_prime(1) is False
        assert is_prime(4) is False
        assert is_prime(9) is False
        assert is_prime(15) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_zero(self):
        assert is_prime(0) is False

    def test_even_composite(self):
        assert is_prime(100) is False


class TestIsEven:
    def test_even(self):
        assert is_even(2) is True
        assert is_even(0) is True
        assert is_even(-4) is True

    def test_odd(self):
        assert is_even(1) is False
        assert is_even(3) is False
        assert is_even(-7) is False


class TestIsPositive:
    def test_positive(self):
        assert is_positive(1) is True
        assert is_positive(0.5) is True

    def test_not_positive(self):
        assert is_positive(0) is False
        assert is_positive(-1) is False


class TestIsNegative:
    def test_negative(self):
        assert is_negative(-1) is True
        assert is_negative(-0.5) is True

    def test_not_negative(self):
        assert is_negative(0) is False
        assert is_negative(1) is False


class TestClamp:
    def test_value_in_range(self):
        assert clamp(5, 0, 10) == 5

    def test_value_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_value_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_value_at_boundary(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)


class TestIsPerfectSquare:
    def test_perfect_squares(self):
        assert is_perfect_square(0) is True
        assert is_perfect_square(1) is True
        assert is_perfect_square(4) is True
        assert is_perfect_square(9) is True
        assert is_perfect_square(16) is True
        assert is_perfect_square(100) is True

    def test_not_perfect_squares(self):
        assert is_perfect_square(2) is False
        assert is_perfect_square(3) is False
        assert is_perfect_square(5) is False

    def test_negative(self):
        assert is_perfect_square(-4) is False


class TestGcd:
    def test_simple(self):
        assert gcd(12, 8) == 4
        assert gcd(15, 5) == 5

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_zero(self):
        assert gcd(5, 0) == 5
        assert gcd(0, 5) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_simple(self):
        assert lcm(4, 6) == 12
        assert lcm(3, 5) == 15

    def test_one_zero(self):
        assert lcm(0, 5) == 0

    def test_both_zero(self):
        with pytest.raises(ValueError):
            lcm(0, 0)

    def test_same_number(self):
        assert lcm(7, 7) == 7

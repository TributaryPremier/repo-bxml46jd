"""Number validation and utility functions."""

import math


def is_prime(n: int) -> bool:
    """Check if a number is prime.

    Raises:
        ValueError: If n is less than 2.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def is_even(n: int) -> bool:
    """Check if a number is even."""
    return n % 2 == 0


def is_positive(n: float) -> bool:
    """Check if a number is positive."""
    return n > 0


def is_negative(n: float) -> bool:
    """Check if a number is negative."""
    return n < 0


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min_val and max_val.

    Raises:
        ValueError: If min_val is greater than max_val.
    """
    if min_val > max_val:
        raise ValueError("min_val cannot be greater than max_val")
    return max(min_val, min(value, max_val))


def is_perfect_square(n: int) -> bool:
    """Check if a number is a perfect square."""
    if n < 0:
        return False
    root = int(math.sqrt(n))
    return root * root == n


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two integers."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of two integers.

    Raises:
        ValueError: If both a and b are zero.
    """
    if a == 0 and b == 0:
        raise ValueError("LCM is not defined for both values being zero")
    return abs(a * b) // gcd(a, b)

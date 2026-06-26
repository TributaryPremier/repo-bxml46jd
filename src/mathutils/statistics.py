"""Statistical operations."""

import math
from collections import Counter


def mean(numbers: list[float]) -> float:
    """Return the arithmetic mean of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute mean of empty list")
    return sum(numbers) / len(numbers)


def median(numbers: list[float]) -> float:
    """Return the median of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute median of empty list")
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
    return sorted_numbers[mid]


def mode(numbers: list[float]) -> list[float]:
    """Return the mode(s) of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute mode of empty list")
    counter = Counter(numbers)
    max_count = max(counter.values())
    return sorted([num for num, count in counter.items() if count == max_count])


def standard_deviation(numbers: list[float]) -> float:
    """Return the population standard deviation of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute standard deviation of empty list")
    avg = mean(numbers)
    variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)


def variance(numbers: list[float]) -> float:
    """Return the population variance of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute variance of empty list")
    avg = mean(numbers)
    return sum((x - avg) ** 2 for x in numbers) / len(numbers)


def percentile(numbers: list[float], p: float) -> float:
    """Return the p-th percentile of a list of numbers.

    Raises:
        ValueError: If the list is empty or p is not in [0, 100].
    """
    if not numbers:
        raise ValueError("Cannot compute percentile of empty list")
    if p < 0 or p > 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_numbers = sorted(numbers)
    index = (p / 100) * (len(sorted_numbers) - 1)
    lower = int(math.floor(index))
    upper = int(math.ceil(index))
    if lower == upper:
        return sorted_numbers[lower]
    fraction = index - lower
    return sorted_numbers[lower] * (1 - fraction) + sorted_numbers[upper] * fraction

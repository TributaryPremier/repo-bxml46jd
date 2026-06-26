"""Comprehensive tests for mathutils.statistics module."""


import pytest

from src.mathutils.statistics import (
    mean,
    median,
    mode,
    percentile,
    standard_deviation,
    variance,
)


class TestMean:
    def test_simple(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([5]) == 5.0

    def test_negative_values(self):
        assert mean([-1, 0, 1]) == 0.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([7]) == 7

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == [2]

    def test_multiple_modes(self):
        assert mode([1, 1, 2, 2, 3]) == [1, 2]

    def test_all_same(self):
        assert mode([5, 5, 5]) == [5]

    def test_no_repeats(self):
        assert mode([1, 2, 3]) == [1, 2, 3]

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mode([])


class TestStandardDeviation:
    def test_simple(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_identical_values(self):
        assert standard_deviation([5, 5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            standard_deviation([])


class TestVariance:
    def test_simple(self):
        result = variance([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 4.0) < 0.01

    def test_identical_values(self):
        assert variance([3, 3, 3]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            variance([])


class TestPercentile:
    def test_50th(self):
        result = percentile([1, 2, 3, 4, 5], 50)
        assert result == 3.0

    def test_0th(self):
        assert percentile([1, 2, 3], 0) == 1.0

    def test_100th(self):
        assert percentile([1, 2, 3], 100) == 3.0

    def test_25th(self):
        result = percentile([1, 2, 3, 4], 25)
        assert result == 1.75

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            percentile([], 50)

    def test_invalid_percentile_low(self):
        with pytest.raises(ValueError):
            percentile([1, 2, 3], -1)

    def test_invalid_percentile_high(self):
        with pytest.raises(ValueError):
            percentile([1, 2, 3], 101)

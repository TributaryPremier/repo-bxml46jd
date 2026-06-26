"""Comprehensive tests for validators.collection_validators module."""

import pytest

from src.validators.collection_validators import (
    chunk,
    flatten,
    has_duplicates,
    is_sorted,
    unique,
    zip_longest,
)


class TestIsSorted:
    def test_sorted_ascending(self):
        assert is_sorted([1, 2, 3, 4, 5]) is True

    def test_not_sorted(self):
        assert is_sorted([3, 1, 2]) is False

    def test_sorted_descending(self):
        assert is_sorted([5, 4, 3, 2, 1], reverse=True) is True

    def test_not_sorted_descending(self):
        assert is_sorted([1, 2, 3], reverse=True) is False

    def test_empty(self):
        assert is_sorted([]) is True

    def test_single_element(self):
        assert is_sorted([1]) is True

    def test_equal_elements(self):
        assert is_sorted([3, 3, 3]) is True


class TestHasDuplicates:
    def test_has_duplicates(self):
        assert has_duplicates([1, 2, 2, 3]) is True

    def test_no_duplicates(self):
        assert has_duplicates([1, 2, 3, 4]) is False

    def test_empty(self):
        assert has_duplicates([]) is False

    def test_all_same(self):
        assert has_duplicates([5, 5, 5]) is True


class TestFlatten:
    def test_nested(self):
        assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_mixed(self):
        assert flatten([1, [2, 3], 4, [5]]) == [1, 2, 3, 4, 5]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_invalid_size(self):
        with pytest.raises(ValueError):
            chunk([1, 2, 3], 0)


class TestUnique:
    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 3, 4]) == [1, 2, 3, 4]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty(self):
        assert unique([]) == []


class TestZipLongest:
    def test_same_length(self):
        result = zip_longest([1, 2], [3, 4])
        assert result == [(1, 3), (2, 4)]

    def test_different_length(self):
        result = zip_longest([1, 2, 3], [4, 5])
        assert result == [(1, 4), (2, 5), (3, None)]

    def test_custom_fillvalue(self):
        result = zip_longest([1, 2, 3], [4], fillvalue=0)
        assert result == [(1, 4), (2, 0), (3, 0)]

    def test_empty(self):
        assert zip_longest() == []

    def test_three_iterables(self):
        result = zip_longest([1], [2, 3], [4, 5, 6])
        assert result == [(1, 2, 4), (None, 3, 5), (None, None, 6)]

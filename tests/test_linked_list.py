"""Comprehensive tests for datastructures.linked_list module."""

import pytest

from src.datastructures.linked_list import LinkedList


class TestLinkedListAppend:
    def test_append_single(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.to_list() == [1]
        assert ll.size() == 1

    def test_append_multiple(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]


class TestLinkedListPrepend:
    def test_prepend_single(self):
        ll = LinkedList()
        ll.prepend(1)
        assert ll.to_list() == [1]

    def test_prepend_multiple(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        ll.prepend(3)
        assert ll.to_list() == [3, 2, 1]


class TestLinkedListDelete:
    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(1) is True
        assert ll.to_list() == [2, 3]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(3) is True
        assert ll.to_list() == [1, 2]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.delete(99) is False

    def test_delete_from_empty(self):
        ll = LinkedList()
        assert ll.delete(1) is False


class TestLinkedListFind:
    def test_find_existing(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.find(2) is True

    def test_find_not_existing(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.find(99) is False

    def test_find_in_empty(self):
        ll = LinkedList()
        assert ll.find(1) is False


class TestLinkedListGetAt:
    def test_get_first(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.get_at(0) == 10

    def test_get_last(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.get_at(1) == 20

    def test_index_out_of_range(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.get_at(5)

    def test_negative_index(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.get_at(-1)


class TestLinkedListInsertAt:
    def test_insert_at_beginning(self):
        ll = LinkedList()
        ll.append(2)
        ll.append(3)
        ll.insert_at(0, 1)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(3)
        ll.insert_at(1, 2)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_end(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.insert_at(2, 3)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_out_of_range(self):
        ll = LinkedList()
        with pytest.raises(IndexError):
            ll.insert_at(5, 1)

    def test_insert_negative_index(self):
        ll = LinkedList()
        with pytest.raises(IndexError):
            ll.insert_at(-1, 1)


class TestLinkedListReverse:
    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []

    def test_reverse_single(self):
        ll = LinkedList()
        ll.append(1)
        ll.reverse()
        assert ll.to_list() == [1]


class TestLinkedListMisc:
    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"

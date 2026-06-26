"""Comprehensive tests for datastructures.queue module."""

import pytest

from src.datastructures.queue import Queue


class TestQueueEnqueueDequeue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()


class TestQueueFrontRear:
    def test_front(self):
        q = Queue()
        q.enqueue(10)
        q.enqueue(20)
        assert q.front() == 10

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.front()

    def test_rear(self):
        q = Queue()
        q.enqueue(10)
        q.enqueue(20)
        assert q.rear() == 20

    def test_rear_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.rear()


class TestQueueState:
    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2
        q.dequeue()
        assert q.size() == 1

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty() is True
        assert q.size() == 0

    def test_contains(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert 1 in q
        assert 3 not in q

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"

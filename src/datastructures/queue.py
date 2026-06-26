"""Queue data structure implementation."""

from collections import deque
from typing import Any


class Queue:
    """A FIFO (First In, First Out) queue implementation."""

    def __init__(self) -> None:
        self._items: deque[Any] = deque()

    def enqueue(self, item: Any) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the front item.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.popleft()

    def front(self) -> Any:
        """Return the front item without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Front from empty queue")
        return self._items[0]

    def rear(self) -> Any:
        """Return the rear item without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Rear from empty queue")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()

    def __contains__(self, item: Any) -> bool:
        """Check if an item is in the queue."""
        return item in self._items

    def __repr__(self) -> str:
        """Return a string representation of the queue."""
        return f"Queue({list(self._items)})"

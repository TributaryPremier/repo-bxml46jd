"""Linked list data structure implementation."""

from typing import Any


class Node:
    """A node in a linked list."""

    def __init__(self, data: Any, next_node: "Node | None" = None) -> None:
        self.data = data
        self.next = next_node


class LinkedList:
    """A singly linked list implementation."""

    def __init__(self) -> None:
        self._head: Node | None = None
        self._size: int = 0

    def append(self, data: Any) -> None:
        """Add an item to the end of the list."""
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data: Any) -> None:
        """Add an item to the beginning of the list."""
        new_node = Node(data, self._head)
        self._head = new_node
        self._size += 1

    def delete(self, data: Any) -> bool:
        """Delete the first occurrence of data.

        Returns:
            True if the item was found and deleted, False otherwise.
        """
        if self._head is None:
            return False

        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return True

        current = self._head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: Any) -> bool:
        """Check if data exists in the list."""
        current = self._head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def get_at(self, index: int) -> Any:
        """Get the item at a specific index.

        Raises:
            IndexError: If the index is out of range.
        """
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        current = self._head
        for _ in range(index):
            current = current.next
        return current.data

    def insert_at(self, index: int, data: Any) -> None:
        """Insert an item at a specific index.

        Raises:
            IndexError: If the index is out of range.
        """
        if index < 0 or index > self._size:
            raise IndexError("Index out of range")
        if index == 0:
            self.prepend(data)
            return
        current = self._head
        for _ in range(index - 1):
            current = current.next
        new_node = Node(data, current.next)
        current.next = new_node
        self._size += 1

    def reverse(self) -> None:
        """Reverse the linked list in place."""
        prev = None
        current = self._head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self._head = prev

    def to_list(self) -> list[Any]:
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0

    def size(self) -> int:
        """Return the number of items in the list."""
        return self._size

    def __repr__(self) -> str:
        """Return a string representation of the list."""
        return f"LinkedList({self.to_list()})"

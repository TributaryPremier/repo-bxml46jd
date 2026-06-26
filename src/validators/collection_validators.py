"""Collection validation and utility functions."""

from typing import Any


def is_sorted(items: list, reverse: bool = False) -> bool:
    """Check if a list is sorted.

    Args:
        items: The list to check.
        reverse: If True, check for descending order.
    """
    if len(items) <= 1:
        return True
    if reverse:
        return all(items[i] >= items[i + 1] for i in range(len(items) - 1))
    return all(items[i] <= items[i + 1] for i in range(len(items) - 1))


def has_duplicates(items: list) -> bool:
    """Check if a list contains duplicate elements."""
    return len(items) != len(set(items))


def flatten(nested: list) -> list:
    """Flatten a nested list into a single-level list."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(items: list, size: int) -> list[list]:
    """Split a list into chunks of the specified size.

    Raises:
        ValueError: If size is less than 1.
    """
    if size < 1:
        raise ValueError("Chunk size must be at least 1")
    return [items[i : i + size] for i in range(0, len(items), size)]


def unique(items: list) -> list:
    """Return a list with duplicates removed, preserving order."""
    seen: set = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def zip_longest(*iterables: list, fillvalue: Any = None) -> list[tuple]:
    """Zip iterables together, filling shorter ones with fillvalue."""
    max_len = max(len(it) for it in iterables) if iterables else 0
    result = []
    for i in range(max_len):
        row = tuple(
            it[i] if i < len(it) else fillvalue for it in iterables
        )
        result.append(row)
    return result

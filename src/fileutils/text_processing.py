"""Text file processing utilities."""

import re
from collections import Counter


def count_lines(text: str) -> int:
    """Count the number of lines in a text string."""
    if not text:
        return 0
    return text.count("\n") + (1 if not text.endswith("\n") else 0)


def count_characters(text: str, include_whitespace: bool = True) -> int:
    """Count the number of characters in text.

    Args:
        text: The text to count characters in.
        include_whitespace: Whether to include whitespace in the count.
    """
    if include_whitespace:
        return len(text)
    return len(re.sub(r"\s", "", text))


def word_frequency(text: str) -> dict[str, int]:
    """Return a dictionary of word frequencies.

    Words are normalized to lowercase.
    """
    words = re.findall(r"\b\w+\b", text.lower())
    return dict(Counter(words))


def find_pattern(text: str, pattern: str) -> list[tuple[int, int]]:
    """Find all occurrences of a regex pattern in text.

    Returns:
        A list of (start, end) position tuples.
    """
    return [(m.start(), m.end()) for m in re.finditer(pattern, text)]


def replace_pattern(text: str, pattern: str, replacement: str) -> str:
    """Replace all occurrences of a regex pattern in text."""
    return re.sub(pattern, replacement, text)


def extract_numbers(text: str) -> list[float]:
    """Extract all numbers (int and float) from text."""
    matches = re.findall(r"-?\d+\.?\d*", text)
    return [float(m) for m in matches]


def wrap_text(text: str, width: int) -> str:
    """Wrap text to the specified width.

    Raises:
        ValueError: If width is less than 1.
    """
    if width < 1:
        raise ValueError("Width must be at least 1")
    words = text.split()
    lines = []
    current_line: list[str] = []
    current_length = 0

    for word in words:
        if current_length + len(word) + (1 if current_line else 0) <= width:
            current_line.append(word)
            current_length += len(word) + (1 if len(current_line) > 1 else 0)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]
            current_length = len(word)

    if current_line:
        lines.append(" ".join(current_line))

    return "\n".join(lines)

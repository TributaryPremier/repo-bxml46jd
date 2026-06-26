"""String transformation utilities."""

import re


def reverse(s: str) -> str:
    """Return the reversed string."""
    return s[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())


def camel_to_snake(s: str) -> str:
    """Convert camelCase or PascalCase to snake_case."""
    result = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    result = re.sub(r"([a-z\d])([A-Z])", r"\1_\2", result)
    return result.lower()


def snake_to_camel(s: str, pascal: bool = False) -> str:
    """Convert snake_case to camelCase or PascalCase."""
    components = s.split("_")
    if pascal:
        return "".join(x.capitalize() for x in components)
    return components[0] + "".join(x.capitalize() for x in components[1:])


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length, adding suffix if truncated.

    Raises:
        ValueError: If max_length is less than the length of suffix.
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as the suffix")
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def remove_whitespace(s: str) -> str:
    """Remove all whitespace from a string."""
    return re.sub(r"\s+", "", s)


def count_words(s: str) -> int:
    """Count the number of words in a string."""
    words = s.split()
    return len(words)

"""String validation utilities."""

import re


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def is_anagram(s1: str, s2: str) -> bool:
    """Check if two strings are anagrams (case-insensitive)."""
    cleaned1 = re.sub(r"[^a-zA-Z0-9]", "", s1).lower()
    cleaned2 = re.sub(r"[^a-zA-Z0-9]", "", s2).lower()
    return sorted(cleaned1) == sorted(cleaned2)


def is_valid_email(email: str) -> bool:
    """Check if a string is a valid email address (basic validation)."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Check if a string is a valid URL (basic validation)."""
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_strong_password(password: str) -> bool:
    """Check if a password is strong.

    A strong password has:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def contains_only_digits(s: str) -> bool:
    """Check if a string contains only digits."""
    return bool(s) and s.isdigit()

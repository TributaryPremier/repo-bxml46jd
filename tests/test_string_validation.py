"""Comprehensive tests for stringutils.validation module."""

from src.stringutils.validation import (
    contains_only_digits,
    is_anagram,
    is_palindrome,
    is_strong_password,
    is_valid_email,
    is_valid_url,
)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_empty_string(self):
        assert is_palindrome("") is True


class TestIsAnagram:
    def test_simple_anagram(self):
        assert is_anagram("listen", "silent") is True

    def test_not_anagram(self):
        assert is_anagram("hello", "world") is False

    def test_case_insensitive(self):
        assert is_anagram("Listen", "Silent") is True

    def test_with_spaces(self):
        assert is_anagram("astronomer", "moon starer") is True


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_double_at(self):
        assert is_valid_email("user@@example.com") is False


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("weak1234!") is False

    def test_no_lowercase(self):
        assert is_strong_password("WEAK1234!") is False

    def test_no_digit(self):
        assert is_strong_password("Weakpass!") is False

    def test_no_special(self):
        assert is_strong_password("Weakpass1") is False


class TestContainsOnlyDigits:
    def test_digits(self):
        assert contains_only_digits("12345") is True

    def test_mixed(self):
        assert contains_only_digits("123abc") is False

    def test_empty(self):
        assert contains_only_digits("") is False

    def test_spaces(self):
        assert contains_only_digits("12 34") is False

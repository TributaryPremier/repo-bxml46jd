"""Comprehensive tests for stringutils.transforms module."""

import pytest

from src.stringutils.transforms import (
    camel_to_snake,
    capitalize_words,
    count_words,
    remove_whitespace,
    reverse,
    snake_to_camel,
    truncate,
)


class TestReverse:
    def test_simple(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"

    def test_single_char(self):
        assert reverse("a") == "a"


class TestCapitalizeWords:
    def test_simple(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestCamelToSnake:
    def test_camel_case(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal_case(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_consecutive_caps(self):
        assert camel_to_snake("HTMLParser") == "html_parser"

    def test_single_word(self):
        assert camel_to_snake("word") == "word"


class TestSnakeToCamel:
    def test_to_camel(self):
        assert snake_to_camel("snake_case") == "snakeCase"

    def test_to_pascal(self):
        assert snake_to_camel("snake_case", pascal=True) == "SnakeCase"

    def test_single_word(self):
        assert snake_to_camel("word") == "word"

    def test_multiple_underscores(self):
        assert snake_to_camel("one_two_three") == "oneTwoThree"


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 7, suffix="~") == "hello ~"

    def test_invalid_max_length(self):
        with pytest.raises(ValueError):
            truncate("hello", 2, suffix="...")


class TestRemoveWhitespace:
    def test_spaces(self):
        assert remove_whitespace("hello world") == "helloworld"

    def test_tabs_and_newlines(self):
        assert remove_whitespace("a\tb\nc") == "abc"

    def test_no_whitespace(self):
        assert remove_whitespace("hello") == "hello"


class TestCountWords:
    def test_simple(self):
        assert count_words("hello world") == 2

    def test_empty(self):
        assert count_words("") == 0

    def test_multiple_spaces(self):
        assert count_words("  hello   world  ") == 2

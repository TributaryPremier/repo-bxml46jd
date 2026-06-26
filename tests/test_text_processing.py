"""Comprehensive tests for fileutils.text_processing module."""

import pytest

from src.fileutils.text_processing import (
    count_characters,
    count_lines,
    extract_numbers,
    find_pattern,
    replace_pattern,
    word_frequency,
    wrap_text,
)


class TestCountLines:
    def test_empty_string(self):
        assert count_lines("") == 0

    def test_single_line(self):
        assert count_lines("hello") == 1

    def test_multiple_lines(self):
        assert count_lines("line1\nline2\nline3") == 3

    def test_trailing_newline(self):
        assert count_lines("line1\nline2\n") == 2


class TestCountCharacters:
    def test_simple(self):
        assert count_characters("hello") == 5

    def test_with_whitespace_included(self):
        assert count_characters("hello world") == 11

    def test_without_whitespace(self):
        assert count_characters("hello world", include_whitespace=False) == 10

    def test_empty_string(self):
        assert count_characters("") == 0


class TestWordFrequency:
    def test_simple(self):
        result = word_frequency("hello world hello")
        assert result == {"hello": 2, "world": 1}

    def test_case_insensitive(self):
        result = word_frequency("Hello HELLO hello")
        assert result == {"hello": 3}

    def test_empty_string(self):
        assert word_frequency("") == {}


class TestFindPattern:
    def test_simple_pattern(self):
        result = find_pattern("hello world hello", "hello")
        assert len(result) == 2
        assert result[0] == (0, 5)
        assert result[1] == (12, 17)

    def test_no_match(self):
        assert find_pattern("hello world", "xyz") == []

    def test_regex_pattern(self):
        result = find_pattern("abc123def456", r"\d+")
        assert len(result) == 2


class TestReplacePattern:
    def test_simple_replace(self):
        assert replace_pattern("hello world", "world", "python") == "hello python"

    def test_regex_replace(self):
        assert replace_pattern("abc 123 def", r"\d+", "NUM") == "abc NUM def"

    def test_no_match(self):
        assert replace_pattern("hello", "xyz", "abc") == "hello"


class TestExtractNumbers:
    def test_integers(self):
        assert extract_numbers("I have 3 cats and 2 dogs") == [3.0, 2.0]

    def test_floats(self):
        assert extract_numbers("Temperature is 98.6 degrees") == [98.6]

    def test_negative(self):
        assert extract_numbers("Offset is -5") == [-5.0]

    def test_no_numbers(self):
        assert extract_numbers("no numbers here") == []


class TestWrapText:
    def test_simple_wrap(self):
        result = wrap_text("hello world foo bar", 11)
        assert result == "hello world\nfoo bar"

    def test_no_wrap_needed(self):
        assert wrap_text("short", 20) == "short"

    def test_invalid_width(self):
        with pytest.raises(ValueError):
            wrap_text("hello", 0)

    def test_single_word_per_line(self):
        result = wrap_text("a b c", 1)
        assert result == "a\nb\nc"

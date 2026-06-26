"""Comprehensive tests for the text_processor module."""

import pytest

from src.text_processor import (
    capitalize_words,
    char_count,
    count_vowels,
    is_palindrome,
    most_common_words,
    remove_duplicates,
    reverse_string,
    slugify,
    truncate,
    word_count,
)


class TestWordCount:
    def test_basic(self):
        assert word_count("hello world") == 2

    def test_multiple_spaces(self):
        assert word_count("hello   world") == 2  # split() handles multiple spaces

    def test_empty_string(self):
        assert word_count("") == 0

    def test_whitespace_only(self):
        assert word_count("   ") == 0

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            word_count(123)

    def test_single_word(self):
        assert word_count("hello") == 1


class TestCharCount:
    def test_with_spaces(self):
        assert char_count("hello world") == 11

    def test_without_spaces(self):
        assert char_count("hello world", include_spaces=False) == 10

    def test_empty_string(self):
        assert char_count("") == 0

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            char_count(None)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            reverse_string(123)

    def test_with_spaces(self):
        assert reverse_string("ab cd") == "dc ba"


class TestIsPalindrome:
    def test_simple(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_with_punctuation(self):
        assert is_palindrome("Was it a car or a cat I saw?") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            is_palindrome(123)

    def test_single_char(self):
        assert is_palindrome("a") is True


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_all_lower(self):
        assert capitalize_words("the quick brown fox") == "The Quick Brown Fox"

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            capitalize_words(None)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("short", 10) == "short"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="~") == "hello wo~"

    def test_max_length_too_short_raises(self):
        with pytest.raises(ValueError, match="max_length must be at least"):
            truncate("hello", 2, suffix="...")

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            truncate(123, 5)


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_already_slug(self):
        assert slugify("hello-world") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world_test") == "hello-world-test"

    def test_leading_trailing_spaces(self):
        assert slugify("  hello world  ") == "hello-world"

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            slugify(42)


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_uppercase(self):
        assert count_vowels("HELLO") == 2

    def test_empty_string(self):
        assert count_vowels("") == 0

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            count_vowels(123)


class TestMostCommonWords:
    def test_basic(self):
        text = "the cat sat on the mat the cat"
        result = most_common_words(text, 2)
        assert result[0] == ("the", 3)
        assert result[1] == ("cat", 2)

    def test_limit(self):
        text = "a b c d e f g"
        result = most_common_words(text, 3)
        assert len(result) == 3

    def test_empty_string(self):
        assert most_common_words("") == []

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            most_common_words(123)

    def test_single_word(self):
        result = most_common_words("hello", 5)
        assert result == [("hello", 1)]


class TestRemoveDuplicates:
    def test_basic(self):
        assert remove_duplicates("the the cat cat") == "the cat"

    def test_no_duplicates(self):
        assert remove_duplicates("one two three") == "one two three"

    def test_case_insensitive(self):
        assert remove_duplicates("Hello hello HELLO") == "Hello"

    def test_empty_string(self):
        assert remove_duplicates("") == ""

    def test_non_string_raises(self):
        with pytest.raises(TypeError, match="Input must be a string"):
            remove_duplicates(None)

    def test_preserves_first_occurrence(self):
        result = remove_duplicates("World world Hello hello")
        assert result == "World Hello"

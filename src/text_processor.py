"""Text processing and manipulation utilities."""

import re
from collections import Counter


def word_count(text: str) -> int:
    """Count the number of words in a text."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    if not text.strip():
        return 0
    return len(text.split())


def char_count(text: str, include_spaces: bool = True) -> int:
    """Count characters in text, optionally excluding spaces."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    if include_spaces:
        return len(text)
    return len(text.replace(" ", ""))


def reverse_string(text: str) -> str:
    """Reverse a string."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    return text[::-1]


def is_palindrome(text: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in text.split())


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to a maximum length, appending a suffix if truncated."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as the suffix")
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def count_vowels(text: str) -> int:
    """Count the number of vowels in a string."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    return sum(1 for c in text.lower() if c in "aeiou")


def most_common_words(text: str, n: int = 5) -> list[tuple[str, int]]:
    """Return the n most common words in a text."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    if not text.strip():
        return []
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    return Counter(words).most_common(n)


def remove_duplicates(text: str) -> str:
    """Remove duplicate words from text while preserving order."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    seen = set()
    result = []
    for word in text.split():
        if word.lower() not in seen:
            seen.add(word.lower())
            result.append(word)
    return " ".join(result)

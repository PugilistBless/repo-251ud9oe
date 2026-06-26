"""Input validation utilities."""

import re
from typing import Any


def is_valid_email(email: str) -> bool:
    """Check if a string is a valid email address."""
    if not isinstance(email, str):
        return False
    if len(email) > 254:
        return False
    pattern = (
        r"^[a-zA-Z0-9_%+-]+(\.[a-zA-Z0-9_%+-]+)*"
        r"@[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?"
        r"(\.[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?)*"
        r"\.[a-zA-Z]{2,}$"
    )
    return bool(re.match(pattern, email))


def is_valid_phone(phone: str) -> bool:
    """Check if a string is a valid phone number (US format)."""
    if not isinstance(phone, str):
        return False
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^\+?1?\d{10}$"
    return bool(re.match(pattern, cleaned))


def is_valid_url(url: str) -> bool:
    """Check if a string is a valid URL."""
    if not isinstance(url, str):
        return False
    if len(url) > 2083:
        return False
    pattern = r"^https?://[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?)*(/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip: str) -> bool:
    """Check if a string is a valid IPv4 address."""
    if not isinstance(ip, str):
        return False
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_non_empty_string(value: Any) -> bool:
    """Check if a value is a non-empty string."""
    return isinstance(value, str) and len(value.strip()) > 0


def is_positive_number(value: Any) -> bool:
    """Check if a value is a positive number."""
    if not isinstance(value, (int, float)):
        return False
    if isinstance(value, bool):
        return False
    return value > 0


def is_in_range(value: float, min_val: float, max_val: float) -> bool:
    """Check if a number is within a specified range (inclusive)."""
    if not isinstance(value, (int, float)):
        return False
    if isinstance(value, bool):
        return False
    return min_val <= value <= max_val


def validate_password(password: str) -> dict[str, bool]:
    """Validate password strength. Returns a dict with validation results."""
    if not isinstance(password, str):
        return {
            "has_minimum_length": False,
            "has_uppercase": False,
            "has_lowercase": False,
            "has_digit": False,
            "has_special_char": False,
            "is_valid": False,
        }
    results = {
        "has_minimum_length": len(password) >= 8,
        "has_uppercase": bool(re.search(r"[A-Z]", password)),
        "has_lowercase": bool(re.search(r"[a-z]", password)),
        "has_digit": bool(re.search(r"\d", password)),
        "has_special_char": bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)),
    }
    results["is_valid"] = all(
        [
            results["has_minimum_length"],
            results["has_uppercase"],
            results["has_lowercase"],
            results["has_digit"],
            results["has_special_char"],
        ]
    )
    return results

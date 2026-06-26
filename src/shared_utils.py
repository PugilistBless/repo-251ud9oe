"""Shared validation and utility functions used across modules."""

from typing import Any


def require_list(value: Any) -> list:
    """Validate that value is a list, raising TypeError if not.

    Returns the value unchanged for convenient use.
    """
    if not isinstance(value, list):
        raise TypeError("Input must be a list")
    return value


def require_string(value: Any) -> str:
    """Validate that value is a string, raising TypeError if not.

    Returns the value unchanged for convenient use.
    """
    if not isinstance(value, str):
        raise TypeError("Input must be a string")
    return value


def require_non_empty(data: list, operation: str) -> None:
    """Validate that a list is not empty, raising ValueError if it is.

    Args:
        data: The list to check.
        operation: Name of the operation (used in the error message).
    """
    if not data:
        raise ValueError(f"Cannot compute {operation} of empty list")


def is_numeric(value: Any) -> bool:
    """Check if a value is a numeric type (int or float), excluding booleans."""
    if isinstance(value, bool):
        return False
    return isinstance(value, (int, float))

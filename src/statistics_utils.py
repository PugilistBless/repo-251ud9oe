"""Statistical calculation utilities."""

import math
from collections import Counter


def mean(data: list[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("Cannot compute mean of empty list")
    return sum(data) / len(data)


def median(data: list[float]) -> float:
    """Calculate the median of a list of numbers."""
    if not data:
        raise ValueError("Cannot compute median of empty list")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    return sorted_data[mid]


def mode(data: list) -> list:
    """Return the mode(s) of a list. Returns a list of most common values."""
    if not data:
        raise ValueError("Cannot compute mode of empty list")
    counts = Counter(data)
    max_count = max(counts.values())
    return sorted([item for item, count in counts.items() if count == max_count])


def variance(data: list[float], population: bool = True) -> float:
    """Calculate the variance of a list of numbers."""
    if not data:
        raise ValueError("Cannot compute variance of empty list")
    if len(data) == 1 and not population:
        raise ValueError("Cannot compute sample variance with single value")
    avg = mean(data)
    squared_diffs = [(x - avg) ** 2 for x in data]
    divisor = len(data) if population else len(data) - 1
    return sum(squared_diffs) / divisor


def standard_deviation(data: list[float], population: bool = True) -> float:
    """Calculate the standard deviation of a list of numbers."""
    return math.sqrt(variance(data, population))


def percentile(data: list[float], p: float) -> float:
    """Calculate the p-th percentile of a list of numbers."""
    if not data:
        raise ValueError("Cannot compute percentile of empty list")
    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_data = sorted(data)
    index = (p / 100) * (len(sorted_data) - 1)
    lower = int(math.floor(index))
    upper = int(math.ceil(index))
    if lower == upper:
        return sorted_data[lower]
    fraction = index - lower
    return sorted_data[lower] * (1 - fraction) + sorted_data[upper] * fraction


def correlation(x: list[float], y: list[float]) -> float:
    """Calculate Pearson correlation coefficient between two lists."""
    if len(x) != len(y):
        raise ValueError("Lists must have the same length")
    if len(x) < 2:
        raise ValueError("Lists must have at least 2 elements")
    mean_x = mean(x)
    mean_y = mean(y)
    numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
    denom_x = math.sqrt(sum((xi - mean_x) ** 2 for xi in x))
    denom_y = math.sqrt(sum((yi - mean_y) ** 2 for yi in y))
    if denom_x == 0 or denom_y == 0:
        raise ValueError("Cannot compute correlation when standard deviation is zero")
    return numerator / (denom_x * denom_y)


def z_score(value: float, data: list[float]) -> float:
    """Calculate the z-score of a value relative to a dataset."""
    if not data:
        raise ValueError("Cannot compute z-score of empty list")
    std = standard_deviation(data)
    if std == 0:
        raise ValueError("Cannot compute z-score when standard deviation is zero")
    return (value - mean(data)) / std

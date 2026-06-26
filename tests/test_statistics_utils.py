"""Comprehensive tests for the statistics_utils module."""

import math

import pytest

from src.statistics_utils import (
    correlation,
    mean,
    median,
    mode,
    percentile,
    standard_deviation,
    variance,
    z_score,
)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([7]) == 7.0

    def test_floats(self):
        assert mean([1.5, 2.5, 3.5]) == 2.5

    def test_negative_numbers(self):
        assert mean([-1, 0, 1]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot compute mean of empty list"):
            mean([])

    def test_non_list_raises(self):
        with pytest.raises(TypeError, match="data must be a list"):
            mean((1, 2, 3))

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements in data must be numeric"):
            mean([1, "two", 3])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([10]) == 10

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot compute median of empty list"):
            median([])

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements in data must be numeric"):
            median(["a", "b", "c"])

    def test_negative_numbers(self):
        assert median([-5, -1, -3]) == -3


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == [2]

    def test_multiple_modes(self):
        assert mode([1, 1, 2, 2, 3]) == [1, 2]

    def test_all_same(self):
        assert mode([5, 5, 5]) == [5]

    def test_all_unique(self):
        assert mode([1, 2, 3]) == [1, 2, 3]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot compute mode of empty list"):
            mode([])

    def test_non_list_raises(self):
        with pytest.raises(TypeError, match="data must be a list"):
            mode("abc")


class TestVariance:
    def test_population_variance(self):
        result = variance([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 4.0) < 1e-10

    def test_sample_variance(self):
        result = variance([2, 4, 4, 4, 5, 5, 7, 9], population=False)
        expected = 32 / 7
        assert abs(result - expected) < 1e-10

    def test_zero_variance(self):
        assert variance([5, 5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot compute variance of empty list"):
            variance([])

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements in data must be numeric"):
            variance([1, True, 3])

    def test_single_value_sample_raises(self):
        with pytest.raises(ValueError, match="Cannot compute sample variance"):
            variance([5], population=False)

    def test_single_value_population(self):
        assert variance([5]) == 0.0


class TestStandardDeviation:
    def test_basic(self):
        data = [2, 4, 4, 4, 5, 5, 7, 9]
        assert abs(standard_deviation(data) - 2.0) < 1e-10

    def test_sample_std(self):
        data = [2, 4, 4, 4, 5, 5, 7, 9]
        result = standard_deviation(data, population=False)
        expected = math.sqrt(32 / 7)
        assert abs(result - expected) < 1e-10

    def test_zero_std(self):
        assert standard_deviation([3, 3, 3]) == 0.0


class TestPercentile:
    def test_50th(self):
        assert percentile([1, 2, 3, 4, 5], 50) == 3.0

    def test_0th(self):
        assert percentile([1, 2, 3, 4, 5], 0) == 1.0

    def test_100th(self):
        assert percentile([1, 2, 3, 4, 5], 100) == 5.0

    def test_25th(self):
        assert percentile([1, 2, 3, 4, 5], 25) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot compute percentile of empty list"):
            percentile([], 50)

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements in data must be numeric"):
            percentile([1, None, 3], 50)

    def test_invalid_percentile_high(self):
        with pytest.raises(ValueError, match="Percentile must be between 0 and 100"):
            percentile([1, 2, 3], 101)

    def test_invalid_percentile_low(self):
        with pytest.raises(ValueError, match="Percentile must be between 0 and 100"):
            percentile([1, 2, 3], -1)

    def test_interpolation(self):
        result = percentile([1, 2, 3, 4], 30)
        assert isinstance(result, float)


class TestCorrelation:
    def test_perfect_positive(self):
        assert abs(correlation([1, 2, 3, 4, 5], [2, 4, 6, 8, 10]) - 1.0) < 1e-10

    def test_perfect_negative(self):
        assert abs(correlation([1, 2, 3, 4, 5], [10, 8, 6, 4, 2]) - (-1.0)) < 1e-10

    def test_no_correlation(self):
        x = [1, 2, 3, 4, 5]
        y = [2, 4, 1, 5, 3]
        result = correlation(x, y)
        assert -1 <= result <= 1

    def test_mismatched_lengths_raises(self):
        with pytest.raises(ValueError, match="Lists must have the same length"):
            correlation([1, 2, 3], [1, 2])

    def test_too_short_raises(self):
        with pytest.raises(ValueError, match="Lists must have at least 2 elements"):
            correlation([1], [2])

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements in x must be numeric"):
            correlation(["a", "b"], [1, 2])

    def test_zero_std_raises(self):
        with pytest.raises(ValueError, match="Cannot compute correlation"):
            correlation([5, 5, 5], [1, 2, 3])


class TestZScore:
    def test_mean_value(self):
        data = [10, 20, 30, 40, 50]
        assert abs(z_score(30, data)) < 1e-10

    def test_above_mean(self):
        data = [10, 20, 30, 40, 50]
        result = z_score(50, data)
        assert result > 0

    def test_below_mean(self):
        data = [10, 20, 30, 40, 50]
        result = z_score(10, data)
        assert result < 0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot compute z-score of empty list"):
            z_score(5, [])

    def test_non_numeric_value_raises(self):
        with pytest.raises(TypeError, match="value must be numeric"):
            z_score("five", [1, 2, 3])

    def test_zero_std_raises(self):
        with pytest.raises(ValueError, match="Cannot compute z-score when standard deviation"):
            z_score(5, [5, 5, 5])

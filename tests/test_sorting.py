"""Comprehensive tests for the sorting module."""

import pytest

from src.sorting import (
    binary_search,
    bubble_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    selection_sort,
)


class TestBubbleSort:
    def test_sorted_list(self):
        assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_unsorted(self):
        assert bubble_sort([3, 1, 4, 1, 5, 9]) == [1, 1, 3, 4, 5, 9]

    def test_empty_list(self):
        assert bubble_sort([]) == []

    def test_single_element(self):
        assert bubble_sort([42]) == [42]

    def test_duplicates(self):
        assert bubble_sort([3, 3, 1, 1, 2, 2]) == [1, 1, 2, 2, 3, 3]

    def test_does_not_modify_original(self):
        original = [3, 1, 2]
        bubble_sort(original)
        assert original == [3, 1, 2]

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            bubble_sort("not a list")

    def test_negative_numbers(self):
        assert bubble_sort([-3, -1, -2, 0]) == [-3, -2, -1, 0]


class TestInsertionSort:
    def test_sorted_list(self):
        assert insertion_sort([1, 2, 3]) == [1, 2, 3]

    def test_reverse_sorted(self):
        assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_unsorted(self):
        assert insertion_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]

    def test_empty_list(self):
        assert insertion_sort([]) == []

    def test_single_element(self):
        assert insertion_sort([1]) == [1]

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            insertion_sort(123)

    def test_does_not_modify_original(self):
        original = [5, 2, 8]
        insertion_sort(original)
        assert original == [5, 2, 8]


class TestMergeSort:
    def test_sorted_list(self):
        assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]

    def test_reverse_sorted(self):
        assert merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]

    def test_unsorted(self):
        assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]

    def test_empty_list(self):
        assert merge_sort([]) == []

    def test_single_element(self):
        assert merge_sort([7]) == [7]

    def test_duplicates(self):
        assert merge_sort([5, 5, 5, 1, 1]) == [1, 1, 5, 5, 5]

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            merge_sort(None)

    def test_negative_numbers(self):
        assert merge_sort([-5, 3, -1, 0, 2]) == [-5, -1, 0, 2, 3]


class TestQuickSort:
    def test_sorted_list(self):
        assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_unsorted(self):
        assert quick_sort([10, 7, 8, 9, 1, 5]) == [1, 5, 7, 8, 9, 10]

    def test_empty_list(self):
        assert quick_sort([]) == []

    def test_single_element(self):
        assert quick_sort([99]) == [99]

    def test_all_same(self):
        assert quick_sort([3, 3, 3, 3]) == [3, 3, 3, 3]

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            quick_sort({1, 2, 3})

    def test_large_list(self):
        import random

        data = list(range(100))
        random.shuffle(data)
        assert quick_sort(data) == list(range(100))


class TestSelectionSort:
    def test_sorted_list(self):
        assert selection_sort([1, 2, 3]) == [1, 2, 3]

    def test_reverse_sorted(self):
        assert selection_sort([3, 2, 1]) == [1, 2, 3]

    def test_unsorted(self):
        assert selection_sort([29, 10, 14, 37, 13]) == [10, 13, 14, 29, 37]

    def test_empty_list(self):
        assert selection_sort([]) == []

    def test_single_element(self):
        assert selection_sort([5]) == [5]

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            selection_sort("hello")

    def test_does_not_modify_original(self):
        original = [9, 1, 5]
        selection_sort(original)
        assert original == [9, 1, 5]


class TestBinarySearch:
    def test_found_middle(self):
        assert binary_search([1, 3, 5, 7, 9], 5) == 2

    def test_found_first(self):
        assert binary_search([1, 3, 5, 7, 9], 1) == 0

    def test_found_last(self):
        assert binary_search([1, 3, 5, 7, 9], 9) == 4

    def test_not_found(self):
        assert binary_search([1, 3, 5, 7, 9], 4) == -1

    def test_empty_list(self):
        assert binary_search([], 5) == -1

    def test_single_element_found(self):
        assert binary_search([42], 42) == 0

    def test_single_element_not_found(self):
        assert binary_search([42], 99) == -1

    def test_invalid_input(self):
        with pytest.raises(TypeError):
            binary_search("not a list", 1)

    def test_string_search(self):
        assert binary_search(["a", "b", "c", "d"], "c") == 2

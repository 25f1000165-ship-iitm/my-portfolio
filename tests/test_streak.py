import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test with an empty list, expecting 0."""
    assert longest_positive_streak([]) == 0

def test_multiple_streaks_longest_wins():
    """Test with multiple streaks to ensure the longest one is returned."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_streaks_with_zeros():
    """Test that zeros correctly break a streak."""
    assert longest_positive_streak([1, 2, 0, 3, 4, 5, 0, 1]) == 3

def test_streaks_with_negatives():
    """Test that negative numbers correctly break a streak."""
    assert longest_positive_streak([1, 2, -5, 3, 4]) == 2

def test_all_positive_numbers():
    """Test a list containing only positive numbers."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_all_non_positive_numbers():
    """Test a list with no positive numbers, expecting 0."""
    assert longest_positive_streak([-1, -2, 0, -5]) == 0

def test_single_element_positive():
    """Test a list with a single positive number."""
    assert longest_positive_streak([10]) == 1

def test_single_element_non_positive():
    """Test a list with a single non-positive number."""
    assert longest_positive_streak([-10]) == 0
    assert longest_positive_streak([0]) == 0

def test_long_streak_at_end():
    """Test when the longest streak is at the end of the list."""
    assert longest_positive_streak([1, 0, 2, 3, 4, 5, 6]) == 5

def test_provided_example_case():
    """Test the specific example from the brief."""
    assert longest_positive_streak([1, 1, 1]) == 3
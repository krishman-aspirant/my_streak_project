import pytest
from streak import longest_positive_streak

def test_empty_list():
    assert longest_positive_streak([]) == 0

def test_all_positive():
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_with_negatives():
    assert longest_positive_streak([1, 2, -1, 4, 5, 6]) == 3

def test_with_zeros():
    assert longest_positive_streak([1, 2, 0, 4, 5, 6]) == 3

def test_multiple_streaks():
    assert longest_positive_streak([1, 2, -1, 4, 5, 6, 0, 1, 2]) == 3

def test_longest_streak_first():
    assert longest_positive_streak([1, 2, 3, -5, 1, 2]) == 3

def test_longest_streak_last():
    assert longest_positive_streak([1, 2, -5, 1, 2, 3]) == 3

def test_single_zero():
    assert longest_positive_streak([0]) == 0

def test_single_negative():
    assert longest_positive_streak([-1]) == 0

def test_no_positive_numbers():
    assert longest_positive_streak([-1, -2, -3]) == 0

def test_mixed_numbers():
    assert longest_positive_streak([1, -2, 3, 4, -5, 6, 7, 8, 0, 9]) == 3
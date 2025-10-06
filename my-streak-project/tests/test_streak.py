import pytest
from streak import longest_positive_streak

def test_empty_input():
    assert longest_positive_streak([]) == 0

def test_all_positive_sequence():
    assert longest_positive_streak([1, 1, 1]) == 3

def test_multiple_streaks_longest_wins():
    # two positive streaks: [2,3] => 2 and [5,6,7] => 3, longest is 3
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_zeros_and_negatives_break_streaks():
    assert longest_positive_streak([0, -1, 2, 2, 0, -3, 4]) == 2

def test_single_zero_and_negative():
    assert longest_positive_streak([0]) == 0
    assert longest_positive_streak([-5]) == 0

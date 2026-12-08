import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([1], [1]),
        ([], []),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_does_not_modify_original():
    numbers = [3, 1, 2]

    bubble_sort(numbers)

    assert numbers == [3, 1, 2]


def test_bubble_sort_accepts_iterable():
    assert bubble_sort(value for value in [3, 1, 2]) == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3, 4, 5], 55),
        ([3, -3], 18),
        ([0], 0),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_iterable():
    assert sum_of_squares(value for value in [1, 2, 3]) == 14

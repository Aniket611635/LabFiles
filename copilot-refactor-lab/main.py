"""Utility functions for sorting and square-sum calculations."""


def bubble_sort(numbers):
    """Return a sorted copy of a sequence without modifying the original.

    Args:
        numbers: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    numbers = list(numbers)
    end = len(numbers)

    while end > 1:
        last_swap = 0
        for i in range(1, end):
            if numbers[i - 1] > numbers[i]:
                numbers[i - 1], numbers[i] = numbers[i], numbers[i - 1]
                last_swap = i

        if last_swap == 0:
            break
        end = last_swap

    return numbers


def sum_of_squares(numbers):
    """Calculate the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """
    return sum(x ** 2 for x in numbers)


if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Sorted array:", bubble_sort(data))

    numbers = [1, 2, 3, 4, 5]
    print("Sum of squares:", sum_of_squares(numbers))

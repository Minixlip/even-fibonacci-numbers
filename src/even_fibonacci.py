"""Utilities for solving Project Euler problem 2."""


def sum_even_fibonacci(limit: int) -> int:
    """Return the sum of even Fibonacci numbers up to the given limit."""
    if limit < 0:
        raise ValueError("limit must be zero or greater")

    first = 1
    second = 2
    total = 0

    while first <= limit:
        if first % 2 == 0:
            total += first

        first, second = second, first + second

    return total

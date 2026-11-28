
"""
Project Euler - Problem 2
Even Fibonacci Numbers

Find the sum of all even-valued Fibonacci
terms that do not exceed four million.
"""

LIMIT = 4_000_000


def solve():
    """Calculate the sum of even Fibonacci numbers."""

    first = 1
    second = 2
    total = 0

    while second <= LIMIT:
        if second % 2 == 0:
            total += second

        first, second = second, first + second

    return total


if __name__ == "__main__":
    print(solve())


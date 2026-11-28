
"""
Project Euler - Problem 1
Multiples of 3 or 5

Find the sum of all multiples of 3 or 5 below 1000.

Answer: 233168
"""


# ==========================================
# METHOD 1: BRUTE FORCE
# Time Complexity: O(N)
# ==========================================

def brute_force(limit):
    total = 0

    for n in range(1, limit):
        if n % 3 == 0 or n % 5 == 0:
            total += n

    return total


# ==========================================
# METHOD 2: ARITHMETIC SERIES
# Time Complexity: O(1)
# ==========================================

def arithmetic_sum(first, limit, d):
    last = (limit - 1) // d * d
    n = (last - first) // d + 1

    return n * (first + last) // 2


def arithmetic_solution(limit):
    sum3 = arithmetic_sum(3, limit, 3)
    sum5 = arithmetic_sum(5, limit, 5)
    sum15 = arithmetic_sum(15, limit, 15)

    return sum3 + sum5 - sum15


# ==========================================
# RESULTS
# ==========================================

limit = 1000

print("Brute Force:", brute_force(limit))
print("Arithmetic Series:", arithmetic_solution(limit))

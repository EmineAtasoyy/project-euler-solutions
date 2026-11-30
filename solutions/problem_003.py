
"""
Project Euler - Problem 3
Largest Prime Factor

Find the largest prime factor of a given number.
"""


def is_prime(number):
    """Check whether a number is prime."""
    if number <= 1:
        return False

    divisor = 2

    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


def prime_factors(number):
    """Return all prime factors of a number."""
    factors = []
    divisor = 2

    while divisor * divisor <= number:
        if number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        else:
            divisor += 1

    if number > 1:
        factors.append(number)

    return factors


def largest_prime_factor(number):
    """Return the largest prime factor of a number."""
    factors = prime_factors(number)
    return max(factors) if factors else None


if __name__ == "__main__":
    test_number = 13195

    print("Prime factors:", prime_factors(test_number))
    print("Largest prime factor:", largest_prime_factor(test_number))


def prime_factors(n):
    """Return the prime factors of n as a list."""
    factors = []
    divisor = 2

    while divisor * divisor <= n:
        if n % divisor == 0:
            n //= divisor
            factors.append(divisor)
        else:
            divisor += 1

    if n > 1:
        factors.append(n)

    return factors


def smallest_multiple(limit):
    """Find the smallest positive number divisible by all integers from 1 to limit."""
    max_powers = {}

    for number in range(2, limit + 1):
        factors = prime_factors(number)

        for prime in factors:
            power = factors.count(prime)

            if prime not in max_powers or power > max_powers[prime]:
                max_powers[prime] = power

    result = 1

    for prime, power in max_powers.items():
        result *= prime ** power

    return result


if __name__ == "__main__":
    answer = smallest_multiple(20)
    print(answer)

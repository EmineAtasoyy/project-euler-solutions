
"""
Project Euler - Problem 4
Largest Palindrome Product

Find the largest palindrome made from the product
of two 3-digit numbers.
"""


def is_palindrome(number: int) -> bool:
    """Return True if the given number is a palindrome."""
    number_str = str(number)
    return number_str == number_str[::-1]


def largest_palindrome_product() -> int:
    """Find the largest palindrome product of two 3-digit numbers."""
    palindromes = []

    for first_number in range(100, 1000):
        for second_number in range(100, 1000):
            product = first_number * second_number

            if is_palindrome(product):
                palindromes.append(product)

    return max(palindromes)


def main() -> None:
    """Run the solution and display the result."""
    result = largest_palindrome_product()
    print(result)


if __name__ == "__main__":
    main()

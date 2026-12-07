"""
Reusable mathematical functions for the MCPP assignment.
"""


def factorial(n):
    """Return the factorial of a non-negative integer."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("Factorial is defined here for non-negative integers.")

    result = 1
    for number in range(1, n + 1):
        result *= number
    return result


def is_prime(n):
    """Return True if n is a prime number, otherwise False."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 2:
        return False

    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


def reverse_number(n):
    """Return the number formed by reversing the digits of an integer."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise ValueError("Please provide an integer.")

    sign = -1 if n < 0 else 1
    reversed_value = int(str(abs(n))[::-1])
    return sign * reversed_value

# The End

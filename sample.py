# write a program that prints the numbers from 1 to 100.
"""
A simple program that prints numbers from 1 to 100.

This program utilizes a for loop with Python's range() function to iterate 
through numbers from 1 to 100 (inclusive) and prints each number to the console.

Parameters:
    None

Returns:
    None

Example:
    Running this program will output:
    1̥
    2
    3
    ...
    100
"""
for i in range(1, 101):
    print(i)
#write a program to check if a number is prime or not
def is_prime(num):
    """Check if a given number is prime.

    This function determines whether a given number is prime by checking if it has any
    factors other than 1 and itself.

    Args:
        num (int): The number to be checked for primality.

    Returns:
        bool: True if the number is prime, False otherwise.

    Examples:
        >>> is_prime(7)
        True
        >>> is_prime(4)
        False
        >>> is_prime(1)
        False
    """
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True 
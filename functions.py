"""
A collection of 10 utility functions covering common programming tasks.
"""

import math
import re
from collections import Counter


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (ignores case and spaces)."""
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
    return cleaned == cleaned[::-1]


def fibonacci(n: int) -> list[int]:
    """Return a list of the first n Fibonacci numbers."""
    if n <= 0:
        return []
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]


def flatten(nested: list) -> list:
    """Recursively flatten a nested list of arbitrary depth."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def word_frequency(text: str) -> dict[str, int]:
    """Return a dictionary of word frequencies from a string."""
    words = re.findall(r'\b\w+\b', text.lower())
    return dict(Counter(words))


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def is_prime(n: int) -> bool:
    """Return True if n is a prime number."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    for i in range(5, int(math.sqrt(n)) + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True


def chunk_list(lst: list, size: int) -> list[list]:
    """Split a list into chunks of a given size."""
    if size <= 0:
        raise ValueError("Chunk size must be greater than 0.")
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string (case-insensitive)."""
    return sum(1 for char in s.lower() if char in 'aeiou')


def reverse_words(sentence: str) -> str:
    """Reverse the order of words in a sentence."""
    return ' '.join(sentence.split()[::-1])


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between a minimum and maximum."""
    return max(min_val, min(value, max_val))


# --- Quick demo ---
if __name__ == "__main__":
    print("is_palindrome('racecar')     :", is_palindrome("racecar"))
    print("fibonacci(8)                 :", fibonacci(8))
    print("flatten([1,[2,[3,4]],5])     :", flatten([1, [2, [3, 4]], 5]))
    print("word_frequency('hi hi bye') :", word_frequency("hi hi bye"))
    print("celsius_to_fahrenheit(100)   :", celsius_to_fahrenheit(100))
    print("is_prime(17)                 :", is_prime(17))
    print("chunk_list([1-9], 3)         :", chunk_list(list(range(1, 10)), 3))
    print("count_vowels('Hello World')  :", count_vowels("Hello World"))
    print("reverse_words('Hello World') :", reverse_words("Hello World"))
    print("clamp(15, 0, 10)             :", clamp(15, 0, 10))

"""
Seed the database with sample problems
Run this script after creating the database and tables
"""

import sys

sys.path.insert(0, "/path/to/backend")

from app.database import SessionLocal, engine
from app.models import Problem
from sqlalchemy.orm import Session

# Sample problems data
SAMPLE_PROBLEMS = [
    {
        "title": "Fix the Addition Function",
        "description": "The add function is supposed to return the sum of two numbers, but it currently returns their difference. Fix it.",
        "code_snippet": "def add(a, b):\n    return a - b",
        "expected_output": "15",
        "function_name": "add",
    },
    {
        "title": "String Reversal",
        "description": "Create a function that reverses a string. The current implementation is incomplete.",
        "code_snippet": "def reverse_string(s):\n    return s",
        "expected_output": "dlrow olleH",
        "function_name": "reverse_string",
    },
    {
        "title": "Count Vowels",
        "description": "Write a function that counts the number of vowels in a string.",
        "code_snippet": "def count_vowels(text):\n    return 0",
        "expected_output": "3",
        "function_name": "count_vowels",
    },
    {
        "title": "Find Maximum",
        "description": "Implement a function that finds the maximum value in a list without using the max() function.",
        "code_snippet": "def find_max(numbers):\n    return numbers[0]",
        "expected_output": "99",
        "function_name": "find_max",
    },
    {
        "title": "Factorial Calculation",
        "description": "Write a function that calculates the factorial of a number. The current implementation has a logic error.",
        "code_snippet": "def factorial(n):\n    if n == 0:\n        return 0\n    return n * factorial(n - 1)",
        "expected_output": "120",
        "function_name": "factorial",
    },
    {
        "title": "Check Palindrome",
        "description": "Determine if a string is a palindrome (reads the same forwards and backwards).",
        "code_snippet": "def is_palindrome(word):\n    return word == word[::-1]",
        "expected_output": "True",
        "function_name": "is_palindrome",
    },
    {
        "title": "Sum of List",
        "description": "Calculate the sum of all numbers in a list without using the sum() function.",
        "code_snippet": "def sum_list(numbers):\n    total = 0\n    for num in numbers:\n        total += num\n    return total",
        "expected_output": "55",
        "function_name": "sum_list",
    },
    {
        "title": "Remove Duplicates",
        "description": "Remove duplicate elements from a list while maintaining order.",
        "code_snippet": "def remove_duplicates(lst):\n    seen = set()\n    result = []\n    for item in lst:\n        if item not in seen:\n            seen.add(item)\n            result.append(item)\n    return result",
        "expected_output": "[1, 2, 3, 4, 5]",
        "function_name": "remove_duplicates",
    },
    {
        "title": "Check Even or Odd",
        "description": "Write a function that returns 'Even' if the number is even, 'Odd' if it's odd.",
        "code_snippet": "def check_even_odd(num):\n    if num % 2 == 0:\n        return 'Odd'\n    return 'Even'",
        "expected_output": "Even",
        "function_name": "check_even_odd",
    },
    {
        "title": "Get First and Last",
        "description": "Return a tuple of (first_element, last_element) from a list.",
        "code_snippet": "def first_and_last(lst):\n    return [lst[0], lst[-1]]",
        "expected_output": "(1, 5)",
        "function_name": "first_and_last",
    },
    {
        "title": "Filter Even Numbers",
        "description": "Return a list containing only even numbers from the input list.",
        "code_snippet": "def filter_even(numbers):\n    return []",
        "expected_output": "[2, 4, 6, 8, 10]",
        "function_name": "filter_even",
    },
    {
        "title": "Calculate Average",
        "description": "Calculate the average of all numbers in a list.",
        "code_snippet": "def calculate_average(numbers):\n    return 0",
        "expected_output": "3.0",
        "function_name": "calculate_average",
    },
    {
        "title": "Check Prime Number",
        "description": "Return True if the number is prime, False otherwise.",
        "code_snippet": "def is_prime(n):\n    if n < 2:\n        return True\n    for i in range(2, n):\n        if n % i == 0:\n            return False\n    return True",
        "expected_output": "True",
        "function_name": "is_prime",
    },
]


def seed_database():
    """Seed the database with sample problems"""
    db = SessionLocal()

    try:
        # Check if problems already exist
        existing = db.query(Problem).count()
        if existing > 0:
            print(f"Database already has {existing} problems. Skipping seed.")
            return

        # Create all sample problems
        for problem_data in SAMPLE_PROBLEMS:
            problem = Problem(**problem_data)
            db.add(problem)

        db.commit()
        print(f"Successfully seeded {len(SAMPLE_PROBLEMS)} problems into the database.")

        # Display the problems
        problems = db.query(Problem).all()
        for p in problems:
            print(f"  - [{p.id}] {p.title}")

    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()

import sys
import contextlib
import io
from typing import Any


# Define test cases for each problem function
TEST_CASES = {
    "add": "add(10, 5)",
    "reverse_string": 'reverse_string("Hello world")',
    "count_vowels": 'count_vowels("hello")',
    "find_max": "find_max([1, 99, 45, 23])",
    "factorial": "factorial(5)",
    "is_palindrome": 'is_palindrome("racecar")',
    "sum_list": "sum_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])",
    "remove_duplicates": "remove_duplicates([1, 2, 2, 3, 3, 4, 4, 5])",
    "check_even_odd": "check_even_odd(4)",
    "first_and_last": "first_and_last([1, 2, 3, 4, 5])",
    "filter_even": "filter_even([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])",
    "calculate_average": "calculate_average([1, 2, 3, 4, 5])",
    "is_prime": "is_prime(7)",
}


def execute_code(user_code: str, function_name: str) -> tuple[str, bool]:
    """
    Execute user code and extract function output.

    Returns:
        tuple: (output, success)
    """
    try:
        # Create a namespace for code execution
        namespace = {}

        # Execute the user's code
        exec(user_code, namespace)

        # Get the function from the namespace
        if function_name not in namespace:
            return f"Error: Function '{function_name}' not found in code", False

        # Get the test case for this function
        if function_name not in TEST_CASES:
            return f"Error: No test case defined for function '{function_name}'", False

        test_code = TEST_CASES[function_name]

        # Redirect stdout to capture print statements
        output_buffer = io.StringIO()

        with contextlib.redirect_stdout(output_buffer):
            # Execute the test call
            result = eval(test_code, namespace)

        output = str(result).strip()
        return output, True

    except SyntaxError as e:
        return f"Syntax Error: {str(e)}", False
    except Exception as e:
        return f"Runtime Error: {str(e)}", False

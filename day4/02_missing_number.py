# ============================================================
# Day 4 - Missing Number
# File: 02_missing_number.py
# Topic: Finding a Missing Number in an Array
# ============================================================

# Numbers should be from 1 to n
numbers = [1, 2, 4, 5, 6, 7]

print("Given Array:", numbers)


# Method 1: Using Mathematical Formula
def find_missing_math(arr, n):

    # Calculate the expected sum of numbers from 1 to n
    expected_sum = n * (n + 1) // 2

    # Calculate the actual sum of array elements
    actual_sum = sum(arr)

    # Difference gives the missing number
    missing = expected_sum - actual_sum

    return missing


result1 = find_missing_math(numbers, 7)

print("Missing Number (Math Method):", result1)


# Method 2: Using a Loop
def find_missing_loop(arr, n):

    for number in range(1, n + 1):

        # Check whether the number exists in the array
        if number not in arr:
            return number

    return None


result2 = find_missing_loop(numbers, 7)

print("Missing Number (Loop Method):", result2)


# ============================================================
# Mathematical Method:
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# Loop Method:
# Time Complexity: O(n^2) using a Python list
# Space Complexity: O(1)
# ============================================================

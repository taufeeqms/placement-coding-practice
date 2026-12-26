# ============================================================
# Day 5 - Remove Duplicates
# File: 01_remove_duplicates.py
# Topic: Removing Duplicate Elements from an Array
# ============================================================

# Create a list containing duplicate values
numbers = [4, 7, 4, 2, 9, 7, 5, 2, 8]

print("Original Array:", numbers)


# Method 1: Using a Set
def remove_duplicates_set(arr):

    # Set stores only unique elements
    unique_numbers = set(arr)

    # Convert the set back into a list
    return list(unique_numbers)


result1 = remove_duplicates_set(numbers)

print("Unique Elements using Set:", result1)


# Method 2: Using a Loop
def remove_duplicates_loop(arr):

    unique_numbers = []

    for value in arr:

        # Add the value only if it is not already present
        if value not in unique_numbers:
            unique_numbers.append(value)

    return unique_numbers


result2 = remove_duplicates_loop(numbers)

print("Unique Elements using Loop:", result2)


# Method 3: Using Dictionary
def remove_duplicates_dict(arr):

    unique_numbers = list(dict.fromkeys(arr))

    return unique_numbers


result3 = remove_duplicates_dict(numbers)

print("Unique Elements using Dictionary:", result3)


# ============================================================
# Time Complexity:
# Set Method: O(n) average
# Loop Method: O(n^2)
# Dictionary Method: O(n) average
#
# Space Complexity: O(n)
# ============================================================

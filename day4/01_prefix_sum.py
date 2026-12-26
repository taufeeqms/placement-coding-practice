# ============================================================
# Day 4 - Prefix Sum
# File: 01_prefix_sum.py
# Topic: Understanding Prefix Sum Technique
# ============================================================

# Create a list of numbers
numbers = [5, 10, 15, 20, 25]

print("Original Array:", numbers)


# Method 1: Generate Prefix Sum Array
def create_prefix_sum(arr):

    prefix = []
    running_total = 0

    for value in arr:

        # Add current value to the running total
        running_total += value

        # Store the cumulative sum
        prefix.append(running_total)

    return prefix


result = create_prefix_sum(numbers)

print("Prefix Sum Array:", result)


# Method 2: Find range sum using Prefix Sum
def range_sum(prefix, left, right):

    # Calculate sum between two given indices
    if left == 0:
        return prefix[right]

    return prefix[right] - prefix[left - 1]


answer = range_sum(result, 1, 3)

print("Sum from index 1 to 3:", answer)


# ============================================================
# Time Complexity:
# Building Prefix Sum: O(n)
# Range Sum Query: O(1)
# Space Complexity: O(n)
# ============================================================

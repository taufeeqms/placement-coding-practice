# ============================================================
# Day 2 - Find Maximum and Minimum
# File: 02_find_max_min.py
# Topic: Finding Largest and Smallest Elements in an Array
# ============================================================

# Create a list of numbers
numbers = [34, 12, 89, 5, 67, 23, 91, 10]

# Display the original array
print("Original Array:", numbers)

# Check whether the array is empty
if not numbers:
    print("The array is empty.")

else:
    # Assume the first element is the maximum
    maximum = numbers[0]

    # Assume the first element is the minimum
    minimum = numbers[0]

    # Traverse through the array
    for value in numbers:

        # Check for the largest value
        if value > maximum:
            maximum = value

        # Check for the smallest value
        if value < minimum:
            minimum = value

    # Display the results
    print("Maximum element:", maximum)
    print("Minimum element:", minimum)

# ============================================================
# Time Complexity: O(n)
# Space Complexity: O(1)
# ============================================================

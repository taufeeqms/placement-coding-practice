# ============================================================
# Day 3 - Reverse an Array
# File: 01_reverse_array.py
# Topic: Reversing Array Elements
# ============================================================

# Create a list of numbers
numbers = [15, 25, 35, 45, 55, 65]

print("Original Array:", numbers)

# Method 1: Reverse using two pointers
def reverse_array(arr):

    left = 0
    right = len(arr) - 1

    while left < right:

        # Swap elements at both positions
        arr[left], arr[right] = arr[right], arr[left]

        # Move pointers towards the center
        left += 1
        right -= 1

    return arr


result = reverse_array(numbers)

print("Reversed Array:", result)


# Method 2: Reverse using a loop
values = [10, 20, 30, 40, 50]

reversed_values = []

for i in range(len(values) - 1, -1, -1):
    reversed_values.append(values[i])

print("Original Values:", values)
print("Reversed Values:", reversed_values)


# ============================================================
# Time Complexity:
# Two pointer method: O(n)
# Auxiliary Space: O(1)
# ============================================================

# ============================================================
# Day 2 - Array Traversal
# File: 01_traverse.py
# Topic: Traversing an Array using Python Lists
# ============================================================

# Create a list of numbers
numbers = [12, 25, 8, 46, 19, 33]

# Display the complete list
print("Original Array:", numbers)

# 1. Traverse using direct values
print("\nTraversing using values:")

for value in numbers:
    print(value)

# 2. Traverse using index
print("\nTraversing using index:")

for i in range(len(numbers)):
    print("Index:", i, "Value:", numbers[i])

# 3. Find the sum of all elements
total = 0

for value in numbers:
    total += value

print("\nSum of elements:", total)

# 4. Count the number of elements
count = 0

for value in numbers:
    count += 1

print("Total number of elements:", count)

# 5. Print only even numbers
print("\nEven numbers:")

for value in numbers:
    if value % 2 == 0:
        print(value)

# 6. Print elements in reverse order
print("\nReverse order:")

for i in range(len(numbers) - 1, -1, -1):
    print(numbers[i])

# ============================================================
# Time Complexity:
# Traversing an array: O(n)
# Accessing an element by index: O(1)
# ============================================================

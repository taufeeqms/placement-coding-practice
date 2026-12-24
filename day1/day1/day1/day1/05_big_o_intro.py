# ==================================================
# Day 1 - Introduction to Big O Notation
# Topic: Understanding Time Complexity
# ==================================================

# O(1) - Constant Time
# Accessing one element directly

def get_middle(arr):
    if not arr:
        return None

    middle_index = len(arr) // 2
    return arr[middle_index]


# O(n) - Linear Time
# Visiting every element once

def calculate_total(arr):
    total = 0

    for number in arr:
        total += number

    return total


# O(n^2) - Quadratic Time
# Comparing every element with every other element

def compare_elements(arr):
    for first in arr:
        for second in arr:
            print(first, second)


# O(log n) - Logarithmic Time
# Binary search on a sorted list

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        middle = (left + right) // 2

        if arr[middle] == target:
            return middle
        elif arr[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


# Testing the functions
numbers = [10, 20, 30, 40, 50]

print("Middle element:", get_middle(numbers))
print("Total:", calculate_total(numbers))

print("Pair combinations:")
compare_elements([1, 2, 3])

print("Binary search result:", binary_search(numbers, 40))

# ============================================================
# Day 3 - Two Sum
# File: 02_two_sum.py
# Topic: Finding Two Numbers with a Given Target
# ============================================================

# Create a list of numbers
numbers = [4, 12, 6, 9, 3, 8]

# Target sum
target = 15

print("Array:", numbers)
print("Target:", target)


# Method 1: Using nested loops
def find_two_sum(arr, target):

    for i in range(len(arr)):

        for j in range(i + 1, len(arr)):

            # Check whether two elements equal the target
            if arr[i] + arr[j] == target:
                return [i, j]

    return []


result = find_two_sum(numbers, target)

print("Two Sum Indices:", result)

if result:
    print("First Number:", numbers[result[0]])
    print("Second Number:", numbers[result[1]])
    print("Their Sum:", numbers[result[0]] + numbers[result[1]])
else:
    print("No matching pair found.")


# Method 2: Using Dictionary
def optimized_two_sum(arr, target):

    seen = {}

    for i, value in enumerate(arr):

        # Find the number needed to reach the target
        required = target - value

        # Check whether the required number was seen earlier
        if required in seen:
            return [seen[required], i]

        # Store the current number and its index
        seen[value] = i

    return []


optimized_result = optimized_two_sum(numbers, target)

print("Optimized Two Sum Indices:", optimized_result)


# ============================================================
# Method 1 Time Complexity: O(n^2)
# Method 2 Average Time Complexity: O(n)
# Method 2 Space Complexity: O(n)
# ============================================================

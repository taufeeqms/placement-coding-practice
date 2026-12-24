# ==================================================
# Day 1 - Loops and Functions
# Topic: Repeating Tasks and Reusable Code
# ==================================================

# For loop
print("For Loop:")

for number in range(1, 6):
    print(number)

# While loop
print("While Loop:")

counter = 1

while counter <= 5:
    print("Counter:", counter)
    counter += 1

# Function to calculate square
def calculate_square(number):
    return number * number

print("Square:", calculate_square(6))

# Function to check even or odd
def check_number(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_number(14))
print(check_number(9))

# Function to calculate sum of even numbers
def sum_of_evens(numbers):
    total = 0

    for number in numbers:
        if number % 2 == 0:
            total += number

    return total

values = [2, 5, 8, 11, 14, 17]

print("Sum of even numbers:", sum_of_evens(values))

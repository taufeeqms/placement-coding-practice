# Day 7 - Anagram Checker

first = input("Enter first string: ")
second = input("Enter second string: ")

# Convert both strings to lowercase
first = first.lower()
second = second.lower()

# Check whether both strings have equal length
if len(first) != len(second):
    print("Not an Anagram")

else:
    # Sort both strings
    first_sorted = sorted(first)
    second_sorted = sorted(second)

    # Compare the sorted characters
    if first_sorted == second_sorted:
        print("Anagram")
    else:
        print("Not an Anagram")

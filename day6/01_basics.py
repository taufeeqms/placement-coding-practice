# ============================================================
# Day 6 - String Basics
# File: 01_basics.py
# Topic: Working with Strings in Python
# ============================================================

# Creating a string
message = "Python Programming"

print("Original String:", message)

# 1. Find the length of a string
print("String Length:", len(message))

# 2. Access individual characters
print("First Character:", message[0])
print("Last Character:", message[-1])

# 3. String slicing
print("First Six Characters:", message[0:6])
print("Last Eleven Characters:", message[7:])

# 4. Convert string to uppercase and lowercase
print("Uppercase:", message.upper())
print("Lowercase:", message.lower())

# 5. Check whether a character exists
print("Is 'P' present?", "P" in message)

# 6. Count occurrences of a character
word = "programming"

print("Count of 'm':", word.count("m"))

# 7. Reverse a string using slicing
reversed_message = message[::-1]

print("Reversed String:", reversed_message)

# 8. Traverse through a string
print("Characters in the string:")

for character in message:
    print(character)

# 9. Count vowels in a string
text = "Artificial Intelligence"
vowels = "aeiou"
vowel_count = 0

for character in text.lower():
    if character in vowels:
        vowel_count += 1

print("Number of Vowels:", vowel_count)

# ============================================================
# Time Complexity:
# Length: O(1)
# Character Access: O(1)
# Traversal: O(n)
# Reversing: O(n)
# ============================================================

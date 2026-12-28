# ============================================================
# Day 6 - Palindrome
# File: 02_palindrome.py
# Topic: Checking Whether a String is a Palindrome
# ============================================================

# Given word
word = "LEVEL"

print("Original Word:", word)


# Method 1: Using String Slicing
def check_palindrome(text):

    # Convert text into lowercase
    text = text.lower()

    # Reverse the string
    reversed_text = text[::-1]

    # Compare original and reversed strings
    if text == reversed_text:
        return True

    return False


result = check_palindrome(word)

if result:
    print("Result: It is a Palindrome")
else:
    print("Result: It is not a Palindrome")


# Method 2: Using Two Pointers
def palindrome_two_pointer(text):

    text = text.lower()

    left = 0
    right = len(text) - 1

    while left < right:

        # Compare characters from both ends
        if text[left] != text[right]:
            return False

        # Move towards the center
        left += 1
        right -= 1

    return True


second_result = palindrome_two_pointer(word)

print("Two Pointer Result:", second_result)


# Test multiple words
words = ["MADAM", "LEVEL", "PYTHON", "RADAR"]

print("\nPalindrome Test Results:")

for item in words:

    if check_palindrome(item):
        print(item, "- Palindrome")
    else:
        print(item, "- Not a Palindrome")


# ============================================================
# Slicing Method:
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Two Pointer Method:
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)
# ============================================================

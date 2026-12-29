# Day 8 - First Non-Repeating Character

word = input("Enter a string: ")

frequency = {}

# Count how many times each character appears
for char in word:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

# Find the first character with frequency 1
found = False

for char in word:
    if frequency[char] == 1:
        print("First non-repeating character:", char)
        found = True
        break

if not found:
    print("No non-repeating character found")

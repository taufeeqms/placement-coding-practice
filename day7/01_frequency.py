# Day 7 - Character Frequency

word = input("Enter a string: ")

frequency = {}

# Count each character
for char in word:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

# Display the frequency
print("\nCharacter Frequency:")

for char, count in frequency.items():
    print(char, ":", count)

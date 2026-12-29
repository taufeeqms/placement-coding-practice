# Day 8 - String Rotation

first = input("Enter first string: ")
second = input("Enter second string: ")

# Rotations must have the same length
if len(first) != len(second):
    print("Not a Rotation")

else:
    # Join the first string with itself
    combined = first + first

    # Check whether the second string exists inside it
    if second in combined:
        print("String Rotation")
    else:
        print("Not a Rotation")

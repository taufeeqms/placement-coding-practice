# ==================================================
# Day 1 - Lists Basics
# Topic: Working with Python Lists
# ==================================================

# Creating a list of marks
marks = [78, 85, 92, 67, 88]

# Accessing elements
print("First mark:", marks[0])
print("Last mark:", marks[-1])

# Adding elements
marks.append(95)
print("After append:", marks)

# Inserting an element
marks.insert(2, 90)
print("After insert:", marks)

# Removing an element
marks.remove(67)
print("After remove:", marks)

# Removing the last element
removed_mark = marks.pop()
print("Removed mark:", removed_mark)

# Finding list length
print("Total marks:", len(marks))

# Checking whether a value exists
print("Is 85 present?", 85 in marks)

# Traversing through the list
print("All marks:")

for mark in marks:
    print(mark)

# Calculating total
total = 0

for mark in marks:
    total += mark

print("Total:", total)

# Finding maximum mark
print("Highest mark:", max(marks))

# ==================================================
# Day 1 - Dictionaries and Sets
# Topic: Storing and Managing Data
# ==================================================

# Creating a dictionary
employee = {
    "name": "Arun",
    "department": "CSE",
    "score": 92
}

# Accessing dictionary values
print("Name:", employee["name"])
print("Department:", employee.get("department"))

# Adding a new key-value pair
employee["city"] = "Chennai"

print("Updated employee:", employee)

# Updating an existing value
employee["score"] = 95

print("Updated score:", employee["score"])

# Displaying dictionary keys and values
for key, value in employee.items():
    print(key, ":", value)

# Creating a set
subjects = {"Python", "Java", "Python", "SQL"}

# Sets automatically remove duplicates
print("Subjects:", subjects)

# Adding a new element
subjects.add("DSA")

print("After adding:", subjects)

# Checking membership
print("Is Java available?", "Java" in subjects)

# Removing an element
subjects.discard("SQL")

print("Final subjects:", subjects)

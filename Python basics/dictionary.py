# PYTHON DICTIONARIES

# Create a dictionary using key-value pairs
student = {"name": "Alex", "age": 20, "course": "BCA"}

# Access a value using its key
print(student["name"])
print(student.get("age"))

# Add a new key-value pair
student["city"] = "Delhi"

# Change an existing value
student["age"] = 21

# Remove an item using its key
student.pop("course")

# Remove the last inserted item
student.popitem()

# Check whether a key exists
print("name" in student)

# Get all keys, values, and key-value pairs
print(student.keys())
print(student.values())
print(student.items())

# Loop through dictionary keys
for key in student:
    print(key)

# Loop through keys and values
for key, value in student.items():
    print(key, value)

# Find the number of items
print(len(student))

# Copy a dictionary
student_copy = student.copy()

# Create a dictionary using dict()
person = dict(name="Sam", age=22)

# Merge another dictionary into the current one
student.update({"age": 23, "city": "Mumbai"})

# Remove all items from a dictionary
student.clear()
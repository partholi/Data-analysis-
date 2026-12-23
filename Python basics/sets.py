# PYTHON SETS

# Create a set (sets store unique values)
numbers = {1, 2, 3, 4}
print(numbers)

# Duplicate values are removed automatically
numbers = {1, 2, 2, 3}
print(numbers)

# Create an empty set
empty_set = set()

# Add one item
numbers.add(5)
print(numbers)

# Add multiple items
numbers.update([6, 7, 8])
print(numbers)

# Remove an item (error if it does not exist)
numbers.remove(3)
print(numbers)

# Remove an item safely (no error if missing)
numbers.discard(10)
print(numbers)

# Remove and return a random item
random_number = numbers.pop()
print(random_number)

# Clear all items
numbers.clear()
print(numbers)

# Set length and membership
numbers = {1, 2, 3, 4}
print(len(numbers))
print(2 in numbers)

# Loop through a set
for item in numbers:
    print(item)

# Union: all items from both sets
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)
print(a.union(b))

# Intersection: common items
print(a & b)
print(a.intersection(b))

# Difference: items in a but not in b
print(a - b)
print(a.difference(b))

# Symmetric difference: items in either set, but not both
print(a ^ b)
print(a.symmetric_difference(b))

# Check subset and superset
print({1, 2}.issubset(a))
print(a.issuperset({1, 2}))

# Check whether sets have no common items
print({1, 2}.isdisjoint({5, 6}))

# Copy a set
copied_set = a.copy()

# Frozen set: an immutable set
fixed = frozenset([1, 2, 3])
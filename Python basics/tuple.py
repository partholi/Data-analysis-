# PYTHON TUPLES

# Create a tuple
numbers = (10, 20, 30, 40)
single_item = (10,)  # Comma is required for a one-item tuple

# Access tuple items
print(numbers[0])
print(numbers[-1])

# Slice a tuple
print(numbers[1:3])

# Tuples cannot be changed after creation
# numbers[0] = 100  # This causes a TypeError

# Tuple length and membership
print(len(numbers))
print(20 in numbers)

# Loop through a tuple
for number in numbers:
    print(number)

# Tuple methods
values = (10, 20, 10, 30)
print(values.count(10))
print(values.index(20))

# Join tuples
more_numbers = numbers + (50, 60)
print(more_numbers)

# Repeat a tuple
print((1, 2) * 3)

# Unpack a tuple
name, age, city = ("Alex", 21, "Delhi")
print(name, age, city)

# Convert between a list and tuple
my_list = list(numbers)
my_tuple = tuple(my_list)
print(my_list)
print(my_tuple)

# Tuple with mixed data types
student = ("Alex", 21, 85.5, True)
print(student)
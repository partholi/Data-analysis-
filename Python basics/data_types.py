# PYTHON DATA TYPES
# A data type tells Python what kind of value a variable stores.

name = "Alex"          # str: text
age = 20               # int: whole number
height = 1.75          # float: decimal number
is_student = True      # bool: True or False

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))
print("")


# STRING (str)
# A string stores text inside quotation marks.

message = "Hello Python"
print(message)
print(message.upper())
print(len(message))
print("")


# INTEGER (int)
# An integer stores a whole number.

marks = 85
print(marks)
print(marks + 10)
print("")


# FLOAT (float)
# A float stores a number with a decimal point.

price = 99.50
print(price)
print(price * 2)
print("")


# BOOLEAN (bool)
# A Boolean stores either True or False.

is_passed = True
print(is_passed)
print(10 > 5)
print("")


# LIST (list)
# A list stores multiple values and can be changed.

fruits = ["apple", "banana", "mango"]
print(fruits)
print(fruits[0])

fruits.append("orange")
print(fruits)
print("")


# TUPLE (tuple)
# A tuple stores multiple values but cannot be changed.

colours = ("red", "green", "blue")
print(colours)
print(colours[1])
print("")


# SET (set)
# A set stores unique values; duplicate values are removed.

numbers = {1, 2, 3, 2, 1}
print(numbers)

numbers.add(4)
print(numbers)
print("")


# DICTIONARY (dict)
# A dictionary stores values using key-value pairs.

student = {"name": "Alex", "age": 20}
print(student)
print(student["name"])

student["age"] = 21
print(student)
print("")


# NONE (NoneType)
# None represents the absence of a value.

result = None
print(result)
print(type(result))
print("")


# TYPE CONVERSION
# Convert values using int(), float(), and str().

number = int("25")
decimal = float("12.5")
text = str(100)

print(number, type(number))
print(decimal, type(decimal))
print(text, type(text))
print("")


# MUTABLE AND IMMUTABLE
# Lists can be changed, while strings cannot be changed in place.

items = [1, 2, 3]
items.append(4)
print(items)

word = "cat"
word = word + "s"
print(word)
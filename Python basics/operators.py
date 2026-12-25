# PYTHON OPERATORS
# Operators perform operations on values and variables.


# ARITHMETIC OPERATORS
# Perform mathematical calculations.

a = 10
b = 3

print(a + b)    # Addition
print(a - b)    # Subtraction
print(a * b)    # Multiplication
print(a / b)    # Division
print(a // b)   # Floor division
print(a % b)    # Modulus (remainder)
print(a ** b)   # Exponentiation
print("")


# ASSIGNMENT OPERATORS
# Assign or update a variable's value.

number = 10
number += 5
print(number)

number -= 2
print(number)

number *= 2
print(number)
print("")


# COMPARISON OPERATORS
# Compare values and return True or False.

a = 10
b = 5

print(a == b)   # Equal
print(a != b)   # Not equal
print(a > b)    # Greater than
print(a < b)    # Less than
print(a >= b)   # Greater than or equal
print(a <= b)   # Less than or equal
print("")


# LOGICAL OPERATORS
# Combine conditions using and, or, and not.

age = 20
has_id = True

print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)
print("")


# IDENTITY OPERATORS
# is and is not check whether objects are the same object.

a = [1, 2]
b = a
c = [1, 2]

print(a is b)
print(a is c)
print(a is not c)
print("")


# MEMBERSHIP OPERATORS
# in and not in check whether a value exists in a sequence.

fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("orange" not in fruits)
print("")


# BITWISE OPERATORS
# Perform operations on the binary bits of integers.

a = 5       # Binary: 0101
b = 3       # Binary: 0011

print(a & b)    # AND
print(a | b)    # OR
print(a ^ b)    # XOR
print(~a)       # NOT
print(a << 1)   # Left shift
print(a >> 1)   # Right shift
print("")


# OPERATOR PRECEDENCE
# Parentheses can control the order of operations.

result = (2 + 3) * 4
print(result)

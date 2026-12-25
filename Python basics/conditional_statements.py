# PYTHON CONDITIONAL STATEMENTS
# Conditional statements execute code based on conditions.


# IF STATEMENT
# Runs code when a condition is True.

age = 20
if age >= 18:
    print("Adult")
print("")


# IF-ELSE STATEMENT
# else runs when the if condition is False.

age = 16
if age >= 18:
    print("Adult")
else:
    print("Minor")
print("")


# IF-ELIF-ELSE
# Checks multiple conditions in order.

marks = 75
if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")
print("")


# NESTED IF
# An if statement inside another if statement.

age = 20
has_id = True
if age >= 18:
    if has_id:
        print("Entry allowed")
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
# and: both conditions; or: at least one; not: reverses a condition.

age = 20
has_id = True
print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)
print("")


# MEMBERSHIP OPERATORS
# in and not in check whether a value exists in a sequence.

fruits = ["apple", "banana", "mango"]
print("apple" in fruits)
print("orange" not in fruits)
print("")


# IDENTITY OPERATORS
# is and is not check whether two variables refer to the same object.

a = None
b = None
print(a is b)
print(a is not None)
print("")


# SHORT-HAND IF
# Writes a simple if statement on one line.

age = 20
if age >= 18: print("Adult")
print("")


# TERNARY CONDITIONAL EXPRESSION
# Chooses a value using a short if-else expression.

age = 17
result = "Adult" if age >= 18 else "Minor"
print(result)
print("")


# EVEN OR ODD
# % gives the remainder after division.

number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
print("")


# POSITIVE, NEGATIVE OR ZERO
# elif checks another condition if the previous one is False.

number = -5
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
print("")

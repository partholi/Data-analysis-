# PYTHON EXCEPTION HANDLING
# Exception handling prevents a program from crashing when an error occurs.


# TRY-EXCEPT
# try runs code; except handles an error if it occurs.

try:
    number = int("abc")
except ValueError:
    print("Invalid number")
print("")


# HANDLING DIFFERENT EXCEPTIONS
# Different except blocks handle different types of errors.

try:
    number = int(input("Enter a number: "))
    print(10 / number)
except ValueError:
    print("Enter a valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
print("")


# ELSE
# else runs only when no exception occurs in the try block.

try:
    number = int("25")
except ValueError:
    print("Invalid number")
else:
    print("Number:", number)
print("")


# FINALLY
# finally always runs, whether an exception occurs or not.

try:
    file = open("sample.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("File not found")
finally:
    print("Program finished")
print("")


# RAISING EXCEPTIONS
# raise is used to create an exception manually.

age = 15

try:
    if age < 18:
        raise ValueError("Age must be 18 or above")
except ValueError as error:
    print(error)
print("")


# EXCEPTION AS
# as stores the error message in a variable.

try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Error:", error)
print("")

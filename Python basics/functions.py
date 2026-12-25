# PYTHON FUNCTIONS
# A function is a reusable block of code that performs a task.


# CREATING A FUNCTION
# Use def to define a function and call it by its name.

def greet():
    print("Hello Python")

greet()
print("")


# FUNCTION PARAMETERS
# Parameters receive values when a function is called.

def greet(name):
    print("Hello", name)

greet("Alex")
print("")


# RETURN STATEMENT
# return sends a result back from a function.

def add(a, b):
    return a + b

result = add(10, 5)
print(result)
print("")


# DEFAULT PARAMETERS
# A default value is used when no argument is provided.

def greet(name="User"):
    print("Hello", name)

greet()
greet("Alex")
print("")


# KEYWORD ARGUMENTS
# Keyword arguments pass values using parameter names.

def student(name, age):
    print(name, age)

student(age=20, name="Alex")
print("")


# *ARGS
# *args allows a function to receive multiple positional arguments.

def total(*numbers):
    print(sum(numbers))

total(10, 20, 30)
print("")


# **KWARGS
# **kwargs allows a function to receive multiple keyword arguments.

def details(**info):
    print(info)

details(name="Alex", age=20)
print("")

# RECURSION
# A recursive function calls itself until a stopping condition is met.

def factorial(number):
    if number == 1:
        return 1
    return number * factorial(number - 1)

print(factorial(5))
print("")


# LOCAL AND GLOBAL VARIABLES
# Local variables exist inside a function; global variables are defined outside.

message = "Hello"

def show_message():
    name = "Alex"
    print(message)
    print(name)

show_message()
print("")

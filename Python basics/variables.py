# Nice visit back bro 
# You seriously don't remember this T T


# PYTHON VARIABLES
# A variable is a name used to store or refer to a value.

name = "Alex"
age = 20

print(name)
print(age)
print("")

# CREATING VARIABLES
# In Python, create a variable by writing: variable_name = value

city = "Delhi"
marks = 85
height = 1.75
is_student = True

print(city)
print(marks)
print(height)
print(is_student)
print("")

# DATA TYPES
# Python automatically decides the data type from the value.

student_name = "Riya"   # str: text
student_age = 19        # int: whole number
percentage = 87.5       # float: decimal number
passed = True           # bool: True or False

print(type(student_name))
print(type(student_age))
print(type(percentage))
print(type(passed))
print("")

# CHANGING A VARIABLE
# Assign a new value to change what a variable refers to.

score = 50
print(score)

score = 75
print(score)
print("")

# VARIABLE NAMES
# Variable names can contain letters, numbers, and underscores, but cannot start with a number.

first_name = "Sam"
subject2 = "Python"
_total = 500

print(first_name)
print(subject2)
print(_total)
print("")

# CASE SENSITIVITY
# Python treats uppercase and lowercase letters as different variable names.

number = 10
Number = 20

print(number)
print(Number)
print("")

# MULTIPLE ASSIGNMENT
# You can assign values to multiple variables in one line.

x, y, z = 10, 20, 30
print(x, y, z)
print("")

# SAME VALUE TO MULTIPLE VARIABLES
# You can assign one value to several variables at the same time.

a = b = c = 100
print(a, b, c)
print("")

# USING VARIABLES IN CALCULATIONS
# Variables can be used in mathematical expressions.

first_number = 12
second_number = 4

print(first_number + second_number)  # Addition
print(first_number - second_number)  # Subtraction
print(first_number * second_number)  # Multiplication
print(first_number / second_number)  # Division
print("")

# UPDATING A VARIABLE
# The += operator adds a value to the variable's current value.

points = 10
points += 5

print(points)
print("")

# TAKING INPUT
# input() takes information typed by the user and stores it as text.

user_name = input("Enter your name: ")
print("Hello", user_name)
print("")

# CONVERTING INPUT TO A NUMBER
# Use int() when you need to convert input into a whole number.

user_age = int(input("Enter your age: "))
print("Next year you will be", user_age + 1)
print("")

# DECIMAL INPUT
# Use float() to convert input into a decimal number.

price = float(input("Enter the price: "))
print("Price:", price)
print("")

# CONVERTING A NUMBER TO TEXT
# Use str() to convert a number into a string.

quantity = 5
quantity_text = str(quantity)

print("Quantity: " + quantity_text)
print("")

# COMPARING VALUES
# Use == to check whether two values are equal; use = to assign a value.

answer = 10

print(answer == 10)
print(answer == 5)
print("")

# USING VARIABLES TOGETHER
# You can use multiple variables to calculate and store a result.

item_price = 25
item_quantity = 4
total_price = item_price * item_quantity

print("Total price:", total_price)

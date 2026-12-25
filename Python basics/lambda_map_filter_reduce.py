# PYTHON LAMBDA, MAP AND FILTER
# These tools help write and process data with short functions.


# LAMBDA FUNCTION
# lambda creates a small function in a single line.

square = lambda x: x * x
print(square(5))

add = lambda a, b: a + b
print(add(10, 5))
print("")


# MAP FUNCTION
# map() applies a function to every item in an iterable.

numbers = [1, 2, 3, 4]
squares = list(map(lambda x: x * x, numbers))
print(squares)
print("")


# FILTER FUNCTION
# filter() keeps items that satisfy a condition.

numbers = [1, 2, 3, 4, 5, 6]
even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)
print("")


# MAP WITH A NORMAL FUNCTION
# map() can also use a regular function instead of lambda.

def double(x):
    return x * 2

numbers = [1, 2, 3]
result = list(map(double, numbers))
print(result)
print("")


# FILTER WITH A NORMAL FUNCTION
# filter() keeps items for which the function returns True.

def is_adult(age):
    return age >= 18

ages = [12, 20, 16, 25]
adults = list(filter(is_adult, ages))
print(adults)
print("")

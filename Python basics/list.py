# PYTHON LISTS
# A list stores multiple values in one variable.

fruits = ["apple", "banana", "mango"]
print(fruits)
print("")


# ACCESSING AND CHANGING ITEMS
# Use an index to access or replace an item; indexing starts at 0.

print(fruits[0])
print(fruits[-1])

fruits[1] = "orange"
print(fruits)
print("")


# LIST SLICING
# Use [start:end] to get part of a list; end is not included.

numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])
print("")


# APPEND()
# append() adds one item to the end of a list.

fruits.append("grapes")
print(fruits)
print("")


# INSERT()
# insert() adds an item at a chosen position.

fruits.insert(1, "banana")
print(fruits)
print("")


# EXTEND()
# extend() adds multiple items from another list.

fruits.extend(["kiwi", "melon"])
print(fruits)
print("")


# REMOVE()
# remove() deletes the first matching item.

fruits.remove("orange")
print(fruits)
print("")


# POP()
# pop() removes and returns an item; by default, it removes the last item.

removed = fruits.pop()
print(removed)
print(fruits)
print("")


# SORT() AND REVERSE()
# sort() orders a list, while reverse() reverses its current order.

numbers = [4, 1, 3, 2]
numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)
print("")


# COUNT() AND INDEX()
# count() counts matching items, while index() finds the first item's position.

numbers = [10, 20, 10, 30, 10]
print(numbers.count(10))
print(numbers.index(20))
print("")


# LEN() AND IN
# len() counts list items, while in checks whether an item exists.

print(len(fruits))
print("apple" in fruits)
print("")


# LOOPING THROUGH A LIST
# A for loop visits each item in a list.

for fruit in fruits:
    print(fruit)
print("")


# LIST COMPREHENSION
# List comprehension creates a new list using a short expression.

numbers = [1, 2, 3, 4]
squares = [n * n for n in numbers]
print(squares)
print("")


# COPYING A LIST
# copy() creates a separate shallow copy of a list.

original = [1, 2, 3]
new_list = original.copy()
new_list.append(4)

print(original)
print(new_list)
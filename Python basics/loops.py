# PYTHON LOOPS
# Loops repeat a block of code multiple times.


# FOR LOOP
# A for loop goes through each item in a sequence.

fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
print("")


# RANGE()
# range() generates a sequence of numbers.

for i in range(5):
    print(i)
print("")


# WHILE LOOP
# A while loop runs as long as its condition is True.

count = 1

while count <= 5:
    print(count)
    count += 1
print("")


# BREAK
# break stops the loop immediately.

for i in range(1, 6):
    if i == 3:
        break
    print(i)
print("")


# CONTINUE
# continue skips the current iteration and moves to the next one.

for i in range(1, 6):
    if i == 3:
        continue
    print(i)
print("")


# PASS
# pass does nothing; it is used as a placeholder.

for i in range(3):
    pass

print("Loop completed.")
print("")


# NESTED LOOPS
# A nested loop is a loop inside another loop.

for i in range(1, 3):
    for j in range(1, 3):
        print(i, j)
print("")


# ELSE WITH LOOPS
# else runs when a loop finishes normally, without break.

for i in range(3):
    print(i)
else:
    print("Loop finished.")
print("")


# ENUMERATE()
# enumerate() gives each item along with its index.

fruits = ["apple", "banana", "mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)
print("")


# ZIP()
# zip() loops through multiple sequences together.

names = ["Alex", "Sam"]
ages = [20, 21]

for name, age in zip(names, ages):
    print(name, age)
print("")

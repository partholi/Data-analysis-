# MODULES
# A module is a Python file containing reusable code.
import math
print(math.sqrt(25))

# Import a specific function.
from math import sqrt
print(sqrt(36))

# Import using an alias.
import random as r
print(r.randint(1, 10))


# PACKAGES
# A package is a folder containing related modules.
import urllib.parse
print(urllib.parse.quote("hello world"))

# Import a specific function from a package module.
from urllib.parse import quote
print(quote("Python basics"))


# YOUR OWN MODULE
# Import code from another Python file.
import mymodule
mymodule.greet("Alex")

# Import only a specific function.
from mymodule import greet
greet("Alex")
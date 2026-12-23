# PYTHON STRING METHODS

text = "  hello python  "

# Convert to uppercase or lowercase.
print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())

# Remove spaces from the beginning and end.
print(text.strip())
print(text.lstrip())
print(text.rstrip())

# Replace text and split a string into a list.
print(text.replace("python", "world"))
print(text.split())

# Join list items into one string.
words = ["Hello", "Python"]
print(" ".join(words))

# Check the beginning or ending of a string.
print(text.strip().startswith("hello"))
print(text.strip().endswith("python"))

# Find a word or get its position.
print(text.find("python"))
print(text.index("python"))

# Count how many times text appears.
print("banana".count("a"))

# Check the type of characters in a string.
print("hello".isalpha())
print("123".isdigit())
print("hello123".isalnum())
print("hello".islower())
print("HELLO".isupper())
print("   ".isspace())

# Check string length and membership.
print(len(text))
print("python" in text)

# Strings are immutable; create a new string to change them.
name = "sam"
name = name.upper()
print(name)
# Needs to be understood properly otherwise you will forget it.


# PYTHON FILE HANDLING
# File handling allows Python to save, read, and update data in files.

from pathlib import Path

folder = Path("practice_files")
folder.mkdir(exist_ok=True)


# CREATING AND WRITING A FILE
# The "w" mode creates a file or replaces its old content.

file = open(folder / "notes.txt", "w", encoding="utf-8")
file.write("Hello! I am learning Python.\\\\n")
file.write("This is my first text file.\\\\n")
file.close()

print("File created and written successfully.")
print("")


# USING WITH OPEN()
# The with statement automatically closes the file.

with open(folder / "notes.txt", "w", encoding="utf-8") as file:
    file.write("Python makes file handling easy.\\\\n")
    file.write("The file closes automatically.\\\\n")

print("Content written using with open().")
print("")


# READING A FILE
# The "r" mode opens an existing file for reading.

with open(folder / "notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
print("")


# READING LINES
# readline() reads one line, while readlines() returns all lines in a list.

with open(folder / "notes.txt", "r", encoding="utf-8") as file:
    first_line = file.readline()
    print(first_line)

with open(folder / "notes.txt", "r", encoding="utf-8") as file:
    all_lines = file.readlines()
    print(all_lines)
print("")


# READING WITH A LOOP
# A for loop reads the file one line at a time.

with open(folder / "notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

print("")


# APPENDING TO A FILE
# The "a" mode adds new content without deleting existing content.

with open(folder / "notes.txt", "a", encoding="utf-8") as file:
    file.write("This line was added later.\\\\n")

print((folder / "notes.txt").read_text(encoding="utf-8"))
print("")


# FILE MODES
# "r" reads, "w" writes, "a" appends, and "x" creates a new file.

with open(folder / "new_file.txt", "x", encoding="utf-8") as file:
    file.write("This file was created using x mode.")

print("New file created.")
print("")


# FILE POINTER
# tell() shows the current position, and seek() moves the position.

with open(folder / "notes.txt", "r", encoding="utf-8") as file:
    print(file.tell())
    print(file.read(5))
    print(file.tell())
    file.seek(0)
    print(file.read(5))

print("")


# HANDLING FILE ERRORS
# try and except prevent the program from stopping when a file is missing.

try:
    with open(folder / "missing.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("Error: File does not exist.")

print("")


# PATHLIB
# pathlib provides simple methods for working with file paths.

example_file = folder / "example.txt"
example_file.write_text("Learning pathlib.", encoding="utf-8")

print(example_file.read_text(encoding="utf-8"))
print(example_file.exists())
print(example_file.name)
print(example_file.suffix)
print("")


# JSON FILES
# JSON stores structured data such as dictionaries and lists.

import json

student = {"name": "Alex", "age": 20, "course": "BCA"}

with open(folder / "student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with open(folder / "student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print(loaded_student)
print(loaded_student["name"])
print("")


# CSV FILES
# CSV stores table-like data in rows and columns.

import csv

rows = [
    ["Name", "Age", "Course"],
    ["Alex", 20, "BCA"],
    ["Sam", 21, "BSc"]
]

with open(folder / "students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

with open(folder / "students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

print("")


# RENAMING A FILE
# rename() changes the file name or moves it to another location.

old_file = folder / "example.txt"
new_file = folder / "renamed_example.txt"

old_file.rename(new_file)
print(new_file.exists())
print("")


# DELETING A FILE
# unlink() permanently deletes a file.

new_file.unlink()
print(new_file.exists())
print("")


# BINARY FILES
# Binary mode is used for files such as images, PDFs, audio, and videos.
# "rb" reads binary data, while "wb" writes binary data.

# with open("photo.jpg", "rb") as original:
#     with open("photo_copy.jpg", "wb") as copy:
#         copy.write(original.read())

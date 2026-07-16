# Python file detection

# to work with file import os module
import os

# making a test.txt file for this program
file_path = "D:/Python/file handling/test"

if os.path.exists(file_path):
    print(f"the location '{file_path}' exists")

    if os.path.isfile(file_path):
        print("that is a file")
    elif os.path.isdir(file_path):
        print("that is directory")
else:
    print("That location doesn't exist")
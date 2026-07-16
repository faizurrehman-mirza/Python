# Python reading files(.txt, .json, .csv)


file_path = "D:/Python/file handling/output.txt"

try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("file not found")

except PermissionError:
    print("you do not have permission to read the file")


# reading json file
import json
file_path = "D:/Python/file handling/output.json"

try:
    with open(file_path, "r") as file:
        content = json.load(file)
        print(content)

except FileNotFoundError:
    print("file not found")

except PermissionError:
    print("you do not have permission to read the file")




# reading csv file
import csv
file_path = "D:/Python/file handling/output.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)

except FileNotFoundError:
    print("file not found")

except PermissionError:
    print("you do not have permission to read the file")
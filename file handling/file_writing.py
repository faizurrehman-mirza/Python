# Python writing files(.txt, .json, .csv)

txt_data = "I like pizza!"

file_path = "file handling/output.txt"


# w  to write a file
# with open(file=file_path,mode="w") as file:
#     file.write(txt_data)
#     print(f"txt file '{file_path}' was created")


# x is to write a file if it does not exist
# try:
#     with open(file=file_path,mode="x") as file:
#         file.write(txt_data)
#         print(f"txt file '{file_path}' was created")

# except FileExistsError:
#     print("file already exist")


# a to append in the file
# try:
#     with open(file=file_path,mode="a") as file:
#         file.write("\n" + txt_data)
#         print(f"txt file '{file_path}' was created")

# except FileExistsError:
#     print("file already exist")


# working with sequence

# employees = ["faiz","shreya","vaidik","karan"]

# try:
#     with open(file=file_path,mode="w") as file:
#         for employee in employees:
#             file.write(employee + "\n")
#         print(f"txt file '{file_path}' was created")

# except FileExistsError:
#     print("file already exist")



# working with json
# import json
# employee = {
#     "name": "faiz",
#     "age": 21,
#     "job":"developer"

# }
# file_path = "file handling/output.json"

# try:
#     with open(file=file_path,mode="w") as file:
#         json.dump(employee,file, indent =4) # indent used to add spaces
#         print(f"json file '{file_path}' was created")

# except FileExistsError:
#     print("file already exist")


# working with csv file
import csv

employees = [["Name","Age","Job"],
             ["faiz","21","developer"],
             ["vadik","21","cook"],
             ["karan","22","buisnessman"]]

file_path = "file handling/output.csv"

try:
    with open(file=file_path,mode="w",newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{file_path}' was created")

except FileExistsError:
    print("file already exist")
# name = input("Enter your name: ")

# result=len(name)
# print(result)

# # for first occurence of the letter
# letter = name.find("r")
# print(letter)

# # for the last occurence of the letter
# last_letter = name.rfind("r")
# print(last_letter)

# # if not letter found it gives -1
# found = name.find("s")
# print(found)

# # capitalize the string
# print(name.capitalize())

# # uppercase the string
# print(name.upper())

# # lowercase the string
# print(name.lower())

# #find if the string contain digit -- return true if the string contain number
# print(name.isdigit())

# # to find if the string contains only alphabetic character -- using space also return false
# print(name.isalpha())


phone_number = (input("Enter the phone number: "))

# find how many single  character present  in the string
print(phone_number.count("-"))

# replace a character from the string 
print(phone_number.replace("-"," "))

# use the help function to see the multiple methods of the string and any other datatype
print(help(str))
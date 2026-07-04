'''
Typecasting - The process of converting a variable from one data type to another 
str(), int(), float(), bool()
'''
# checking datatype using type()

user_name  = "Faizurrheman"
passing_year = 2026
cgpa = 7.8
is_passed = True


print(type(user_name))
print(type(passing_year))
print(type(cgpa))
print(type(is_passed))

# typecasting 

dob_year = "2004"
dob_year = int(dob_year)
print(type(dob_year))
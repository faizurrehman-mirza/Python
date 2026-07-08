'''
validate user input exercise
1. username is not more than 12 character
2. usrname must not contain spaces
3. usrname must not contain digits
''' 

username = input("Enter your name: ")

if len(username) >= 12:
    print("your name cannot contain more than 12 character")
elif username.count(" ") > 0:
    print("Your name cannot contain spaces")
elif not username.isalpha():
    print("Your username cannot contain digit")
else:
    print(f"Hello {username}!")


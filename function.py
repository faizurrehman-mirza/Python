'''
funtion - a block of reusable code
        place () after the function name to invoke it
'''

# name is an argument
# can send more than one argument

def happy_birthday(name, age):
    print(f"happy birthday to {name}!")
    print(f"Your are {age} old!")
    print("happy birthday to you!")
    print()

happy_birthday("faiz",21)
happy_birthday("shreya",22)
happy_birthday("vaidik",23)

# return - statement used to end a function
            # and send a result back to th caller

def add(x,y):
    z = x + y
    return z

def substract(x,y):
    z = x - y
    return z

def multiply(x,y):
    z = x * y 
    return z

print(add(3,5))
print(substract(7,5))
print(multiply(3,5))

def create_name(first,last):
    first = first.capitalize()
    last = last.capitalize()
    return first+" "+last

full_name = create_name("faizurrehman","mirza")
print(full_name)


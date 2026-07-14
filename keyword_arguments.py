'''
keyword arguments - an argument proceded by an identifier
                    helps with readability
                    order of arguments doesn't matter
                    1.positional, 2. DEFAULT, 3. keyword, 4. arbitrary
'''

def hello(greeting,title,first,last):
    print(f"{greeting} {title} {first} {last}")

# we have to write positional arguments first than the keyword argument
hello("Hello", title = 'Mr.', last = 'mirza',first = 'faiz')


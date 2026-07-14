'''
membership operator - used to test whether a value or variable is hound in a sequence
                        (string, list, tuple, set, or dictionary)
                        1. in
                        2. not in
'''

word = "apple"

letter = input("Guess a letter in the secrect word: ")

if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not food")

# if letter not in word:
#     print(f"{letter} was not food")
    
# else:
#     print(f"There is a {letter}")

email = 'mirza@gmail.com'

if '@' in email and '.' in email:
    print("Valid email!")
else:
    print("not a valid email!")
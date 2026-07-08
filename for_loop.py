'''
for loops - execute a block of code a fixed number of times.
you can iterate over a range, string, sequence, etc.
'''

for x in range(1,11):
    print(x)

for x in range(1,11,2):
    print(x)

credit_card = "123-567-8765-45678"

for x in credit_card:
    print(x)

for x in range(1,21):
    if x == 13:
        continue
    print(x)
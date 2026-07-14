'''
list comprehension - A concise way to create lists in Python
                     Compact and easier to read than traditional loops
                     [expression for value in iterable if condition]
'''

# doubles = []
# for x in range(1,11):
#     doubles.append(x*2)

# print(doubles)

# list comprehension
doubles = [x * 2 for x in range(1,11)]
triples = [x * 3 for x in range(1,11)]
square = [z*z for z in range(1,11)]

print(doubles)
print(triples)
print(square)

fruits = ["apple","banana","mango"]
fruits = [fruit.upper() for fruit in fruits]
print(fruits)

numbers = [1,-2,-3,-4,-5,7,8]
positive_num = [num for num in numbers if num>=0]
negative_num = [num for num in numbers if num<=0]
print(positive_num)
print(negative_num)
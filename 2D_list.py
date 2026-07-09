# fruits = ["apple", "orange", "banana","coconut"]
# vegetables = ["celery","carrots","potatoes"]
# meats = ["chicken","fish","turkey"]

# groceries = [fruits,vegetables,meats]

# other way to define 2D list
groceries = [
    ["apple", "orange", "banana", "coconut"],
    ["celery", "carrots", "potatoes"],
    ["chicken", "fish", "turkey"],
]
# accessing elements in the 2D list
print(groceries)
print(groceries[0])
print(groceries[0][0])
print(groceries[1][1])


# using nested loops on 2D list

for collection in groceries:
    for food in collection:
        print(food, end=" ")
    print()

# can also make tuple in the list
# or 2D tuple
# or set within the tuple


# a example

num_pad = ((1, 2, 3), (4, 5, 6), (7, 8, 9), ("*", 0, "#"))


for row in num_pad:
    for num in row:
        print(num,end = " ")
    print()
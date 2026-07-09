'''
collection - single "variable" used to store multiple values
list - [] ordered and changeable. Duplicates OK

set - {} unordered and ummutable, but Add/Remove OK. NO duplicates

tuple - () ordered and unchangeable. Duplicated OK. FASTER
'''
# understanding list
# fruits = ["apple","orange","banana","coconut"]

# print(fruits[0])
# print(fruits[1:])
# print(fruits[::2])
# print("apple" in fruits)
# print("mango" in fruits)
# print(len(fruits))
# # print(dir(fruits))
# # print(help(fruits))

# # fruits[0] = "pineapple"
# # fruits.append("pineapple")
# # fruits.remove("apple")
# # fruits.insert(0,"pineapple")
# # fruits.sort()
# # fruits.clear()
# print(fruits.index("apple"))
# print(fruits.count("banana"))

# print(fruits)
# # for fruit in fruits:
# #     print(fruit)

# understanding set
# fruits = {"apple","orange","banana","coconut"}

# print("apple" in fruits)
# fruits.add("pineapple")
# fruits.remove("apple")
# print("banana")
# print(fruits)
# print(len(fruits))
# # print(dir(fruits))
# # print(help(fruits))


# understanding tuples

fruits = ("apple","orange","banana","coconut")

# print(dir(fruits))
# print(help(fruits))

print("pineaple" in fruits)
print(fruits.count("coconut"))

for fruit in fruits:
    print(fruit)

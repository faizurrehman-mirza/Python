"""
dictionary - a collection of {key:value} pairs ordered and changeable. No duplicates
"""

capitals = {
    "USA": "Washigton D.C",
    "India": "New Delhi",
    "China": "Beijing",
    "Russia": "Moscow",
}

# print(dir(capitals))
# print(help(capitals))
# print(capitals.get("Japan"))

# if capitals.get("Russsia"):
#     print("That capital exists")
# else:
#     print("That capital doesn't exist")

# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA":"Detroit"})
# capitals.pop("China")
# capitals.popitem()
# capitals.clear()

# print(capitals)

# keys = capitals.keys()
# print(keys)

# values = capitals.values()
# print(values)

items = capitals.items()
for key,value in capitals.items():
    print(f"{key}: {value}")
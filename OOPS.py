'''
object - A "bundle" of related attribute (variables) and methods (functions) 
         Ex. phone, cup, book
         You need a "class" to create many objects


class - (blueprint) used to design the structure and layout of and object
'''

# class Car:
#     # this is a constructor 
#     # it is also called dunder method, dunder means double underscore
#     def __init__(self,model,year,color,for_sale):
#         self.model = model
#         self.year = year
#         self.color = color
#         self.for_sale = for_sale

# importing car module
from car import Car

car1 = Car("Mustang",2024, "red",False)
car2 = Car("swift",2011, "white",False)

print(car1.model)
print(car1.year)
print(car1.color)
print(car1.for_sale)
print()

print(car2.model)
print(car2.year)
print(car2.color)
print(car2.for_sale)

car1.drive()
car2.stop()
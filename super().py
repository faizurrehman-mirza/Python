"""
super() - Function used in  a child class methods from a parent class (superclass).
            Allows you to extend the functionality of the inherited methods
"""


class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f"it is {self.color} and {'filled' if self.is_filled else 'not filled'}")


class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        Shape.__init__(self,color, is_filled)
        self.radius = radius

    def describe(self):
        print(f"it is a circle with an area of {3.14 * self.radius * self.radius}")
        # using same method name in the parent class and child class and accessing both at once
        super().describe()


class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width


class Triangle(Shape):
    def __init__(self, color, is_filled, width, radius):
        super().__init__(color, is_filled)
        self.width = width
        self.radius = radius


    


circle = Circle(color="red",is_filled= True,radius=5)
square = Square(color="blue",is_filled=False,width=4)

print(circle.color)
print(circle.is_filled)
print(f"{circle.radius}cm")

circle.describe()


print(square.color)
print(square.is_filled)
print(f"{square.width}cm")
square.describe()
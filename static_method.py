'''
static methods - A method that belong to a class rather than any object from that class (instance)
                 Ususally used for general utility functions

Instance methods - Best gor operations on instances of the class (objects)

Static methods - Best for utility functions that do not need access to class data
'''

class Employee:

    def __init__(self,name, position):
        self.name = name
        self.position = position
    
    def get_info(self):
        return f"{self.name} = {self.position}"

    @staticmethod
    def is_valid_position(position):
        valid_position = [ "manager","cashier","cook","janitor"]
        return position in valid_position
        
print(Employee.is_valid_position("cook"))
print(Employee.is_valid_position("rocekt scientist"))

employee1 = Employee("faiz" ,"manager")
employee2 = Employee("vaidik" ,"cook")
employee3 = Employee("karan" ,"janitor")

print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())

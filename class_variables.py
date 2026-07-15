'''
class variable - shared among all instances of a class
                 defined outside the constructor
                 Allow you to share data among all objects created from that class
'''

class Student:

    class_year = 2026
    num_students = 0

    def __init__(self,name,age):
        self.name = name
        self.age = age
        Student.num_students += 1


student1 = Student("faiz",21)
student2 = Student("lobhas",22)

print(student1.name)
print(student1.age)
print(student1.class_year)
print(Student.num_students)

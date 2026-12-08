'''create a class Car using __init__().

Requirements:
- brand
- color
- price
'''

class car:
    def __init__(self,brand,color,price):
        self.brand=brand
        self.color=color
        self.price=price
s1=car("Arjun","Black","$20k")
print(s1.brand,s1.color,s1.price)



class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

e1 = Employee("Rahul", 50000)
e2 = Employee("Arjun", 60000)

print(e1.name)
print(e2.salary)



class Student:

    def __init__(self,name, age):
        self.name = name
        self.age = age

s1 = Student("Arjun", 19)

print(s1.name)

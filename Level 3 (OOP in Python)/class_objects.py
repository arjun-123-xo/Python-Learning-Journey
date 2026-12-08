# Class is 
#   class ClassName:
    # Variables             attributes
    # Methods (functions)

#example 
class Student:
    name = "Arjun"
    age = 19
    branch = "CSE-AI"

#     class is a keyword.
# Student is the class name.
# name, age, and branch are class attributes.

class Student:
    name = "Arjun"
    age = 19

# Creating object
s1 = Student()

print(s1.name)
print(s1.age)

# Student → Class.
# s1 → Object.
# s1.name → Accessing the object's attribute.
# s1.age → Accessing the object's attribute.

'''
Q1. Create a class called Car with these attributes:
- brand = "BMW"
- color = "Black"
- speed = 200
Create an object called car1 and print all three attributes.'''

class car:
    brand="BMW"
    color="Black"
    speed="200"

car1=car()
print(car1.brand,car1.color,car1.speed)


'''
Create a class called Employee with:
- name = "Rahul"
- salary = 50000
- department = "AI"
Create two objects, e1 and e2, and print their details.'''


class Employee:
    name ="Rahul"
    salary=50000
    department="AI"
e1=Employee()
e2=Employee()

print(Employee(e1.name))
print(Employee(e2.salary))

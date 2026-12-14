'''Coding Challenge

Create three classes:
- Car → method start() prints "Car started"
- Bike → method start() prints "Bike started"
- Truck → method start() prints "Truck started"
Create one common function:

def vehicle_start(obj):
    # Your code
'''

class Car():
    def start(self):
        print("Car Started ")
    
class Bike():
    def start(self):
        print("Bike Started ")

class Truck():
    def start(self):
        print("Truck started ")

def vehicle_start(obj):
    obj.start()

# To get access to all classes 

c=Car()
b=Bike()
t=Truck()

# and write all needed class in-side last common function

vehicle_start(c)

vehicle_start(c)

vehicle_start(c)



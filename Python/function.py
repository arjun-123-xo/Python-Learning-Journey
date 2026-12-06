#2.Function with parameters:
def greet(name):
    print("Hello", name)

greet("Arjun")

greet("Rahul")


def po(age):
    print("My age is",age)

po(19)


# 1. Define the function first
def add(a, b):
    return a + b



# 2. Call the function outside of its definition
result = add(5, 4)
print(result)  # Output: 9


def evenOdd(x):
    if (x % 2 == 0):
        return "Even"
    else:
        return "Odd"

print(evenOdd(16))
print(evenOdd(7))


def even(a):
    if a%2==0:
        print(a is even)
    else:
        print(a is odd)

b=int(input("Enter any number :"))
even(b)


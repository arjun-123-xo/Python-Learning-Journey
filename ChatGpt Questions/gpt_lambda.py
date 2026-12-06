# Write these three lambda functions yourself:
# 1. cube – accepts a number and returns its cube.
# 2. multiply – accepts two numbers and returns their multiplication.
# 3. greater – accepts two numbers and returns the greater number.

cube=lambda a:a*a*a
print(cube(2))

multiplication=lambda a,b:a*b
a,b=map(int,input("Enter any two number :").split())
print(multiplication(a,b))


greater = lambda a,b:a if a>b else b
a,b=map(int,input("Enter any two number :").split())
print(greater(a,b))


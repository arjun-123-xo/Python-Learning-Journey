
# # Q. Remove duplicate elements from a list using a set.
# numbers = [10, 20, 10, 30, 20, 40]

# num=set(numbers)
# print(num)

# Print all even numbers between 1 and 20 using a loop.

def even(a):
    for i in range(0,a+1):
     if i%2==0:
        print(i)

# Or

def even_1(b):
    for i in range(0,b+1):
     if i%2!=0:
        print(i)
        continue


even(20)
even_1(20)


# Q. Find the sum of numbers from 1 to 10 using a while loop.

total=0
a=int(input("Enter the number want to sum of :"))
i = int=1
while i<=a:
   total=total+i
   i +=1
print(total)



# Q. Create a function that accepts two numbers and returns their multiplication.
#  use function and argument

def multi(a,b):
   print(a*b)
multi(2,4)

# or 

def multi_1(a,b):
   return a*b
print(multi_1(3,2))

# Q. Explain positional and keyword arguments with code.

def student(name,age):
   print("Name :",name)
   print("age :",age)

student("Arjun",19)
student(name="Pradip",age=16)


# Q.Create a function using args that calculates the sum of multiple numbers.

def fun(*arg):
   total=sum(arg)
   return total

print(fun(2,4,5,6,2))


# Q. Create a function using kwargs to display employee details.

def employee(**info):
   for key , value in info.items():
      print(key,"=",value)

employee(name="Arjun",age=19,salary=3000000)


# Q. Create a lambda function to find the square of a number.

square=lambda x:x**2

square(8)
print(square(8))


# Q. Create a lambda function to find the largest of two numbers.

largest= lambda a,b:a if a>b else b

print(largest(6,5))

# Q. Find the factorial of a number using recursion.

def facto(n):
   if n==0 or n==1:
    return 1
   return n*facto(n-1)
print(facto(5))


# Q.  Print numbers from 10 to 1 using recursion.
def num(n):
   if num==0:
    return
   print(num)
   num(n-1)

num(10)

# Q . Scope
x = 100

def display():
    x = 50
    print(x)

display()
print(x)

# Q. Find all palindrome words from a list using filter().


# Q. Find the average of numbers using reduce().

# Q. Use map() and filter() together to get squares of even numbers.

# Q. Given a list, find the second-largest unique number without using sort() or sorted().

numbers = [100, 50, 100, 80, 30]
large=float('-inf')
second_large=float('-inf')

for num in numbers:
   if num>large:
      second_large=large
      large=num
   elif num>second_large and num!=large:
      second_large=num

print("2nd large number is :",second_large)




# Q. Frequency Counter
#    Count the frequency of every element without using Counter.




#Q.1 Using function check whether the given input is an odd or even 

def even(a):
    if a%2==0:
        print(a ,"is even")
    else:
        print(a ,"is odd")

b=int(input("Enter any number :"))
even(b)

# Q.2 calculate the sum of any number using function
def sum(a,b,c):
    add=a+b+c+d
    print(add)

a,b,c=int(input("Enter any three number :"))
sum()

# Q.3 Create a function greet() that prints:
def greet():
    print("Hello Arjun, Welcome to Python!")

greet()

#Q.4 Create a function add() that adds two numbers and prints their sum.

def add(a,b):
    sum=a+b
    print("sum =",sum)

x=10
y=20
add(x,y)


# Q3.Create a function check_even() that checks whether a number is even or odd.

def check_even(f):
    if f%2==0:
        print(even)
    else:
        print(odd)

g=7
check_even(g)


# Q 4. Create a function that accepts three numbers and prints the largest number.

def largest(a,b,c):
    if a>b and a>c:
        print(a)
    elif b>a and b>c:
        print(b)
    else:
        print(c)

x,y,z= map(input("Enter three numbers: ")).split()

largest(x,y,z)

# Q.5 Create a function that calculates the factorial of a number.
def fact(a):
    facto=1
    for i in range(1,a+1):
        facto=facto*(i)
    print(facto)

o=int(input("Input :"))

fact(o)

# Q6.Create a function that checks whether a given word is a palindrome.
def palindrome(word):
    if word==word[::-1]:
        print("It is palindrom")
    else :
        print("Not a palindrome")

a=str(input("Emter any word :"))
palindrome(a)

#Q7.Create a function that accepts a list of marks and returns the average.

def average(list):
    aver=0
    for i in list:
        aver=aver+i
    return aver/len(list)

lis=[80, 90, 70, 85, 95] #[20,20,10,40]
result=average(lis)
print(result)


# Q8. Create a function that accepts a sentence and:
# - Removes extra spaces at the beginning and end.
# - Converts all letters to lowercase.

def text(sentence):
    print(sentence.strip().lower())

message=str(input("Give your message :"))
text(message)



##  Default Argument's 
# Q.Coding assignment: Create a function welcome() that accepts name and course, 
# where course has a default value of "Artificial Intelligence". Print both values.

def welcome(name,course="Artificial Intelligence"):
    print("My name is :",name," and My course is ",course)

welcome("Arjun")


## Positinal and Keyword argument 

# Create a function called employee_info():
# - Parameters: name, age, salary.
# - Print all three values.
# - First call using positional arguments.
# - Second call using keyword arguments.
# - Third call using a combination of positional and keyword arguments.


def employee_info(name,age,salary):
    print(name,age,salary)

employee_info("Arjun",19,"30LPA")

employee_info(name="Arjun",salary="30LPA",age=19)

employee_info("Arjun",age=19,salary="30LPA")


# Not exist  employee_info(name="Arjun",19,300)

## Variable arguments (*parameters_name ,**P_N)

# Let's calculate their sum

def sum(*total):
    total_1=0
    for i in total:
        total_1=total_1+i
    print(total_1)

sum(20,20,10)

# Q. Create a function add_numbers(*args) that accepts any number of numbers and returns their sum.
#    Test it with:

def add_numbers(*total):
    sum=0
    for i in total:
        sum +=i
    print(sum)
add_numbers(10, 20)
add_numbers(10, 20, 30, 40)

# Q. Create a function student_details(**kwargs) that accepts and prints multiple student details.
#    Test it with:

def student_details(**info):
    print(info["name"])
    print(info["age"])             # How to access the dictionary 
    print(info["branch"])

student_details(name="Arjun", age=19, branch="CSE-AI")

# (or)

def stud(**infos):
    for key,value in infos.items():
        print(key,"=",value )

stud(name="Arjun", age=19, branch="CSE-AI")




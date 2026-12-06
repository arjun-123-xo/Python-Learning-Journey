# # 1) Print my name , college and branch
# print("Hii I am Arjun")
# print("College : GHRCEM, Pune")
# print("In branch CSE-AI")

# # 2) Take Two numbers and calculate their sum

# a=int(input("Enter first Number :"))
# b=int(input("Enter second Number :"))
# print("Sum :",a+b)

# # 3) Check the given input number is even or odd 

# I=float(input("Enter the Number :"))

# if I%2==0 :
#     print(I ,"is a Even Number ")
# else :
#     print(I ,"is Odd Number ")

# # 4) Find largest of three number 

# a,b,c=map(int,input("Enter the Three Numbers :").split())

# if a>b and a>c :
#     print(a ,"is the largest among three  ")
# elif b>c and b>a :
#     print(b ,"is largest among  three ")
# else:
#     print(c ," is largest among three ")

# # 5) Print the multiplication table

# num=int(input("Enter the number for creating table :"))

# for i in range(1,10):
#     print(num ,"*", i,"=",num*i)


# # 6) Find factorial on a number

# num=int(input("Enter a number :"))

# fact=1
# for i in range(1,num+1):
#     fact=fact*i

# print("Factorial of ",i,"is :",fact)

# #7) Print the sum of even number from 1 to 100

# sum=0
# for i in range(1,101):
#     if i%2==0:
#         sum=sum+i
# print("The sum is :",sum)


# # 8) square of number 

# def square(num):
#     return num * num

# result = square(5)

# print("Square is:", result)

# def show():
#     print("Hello")

# show()

# def multi(a,b):
#     return a*b
# result=multi(3,3)
# print(result)

# text=str(input("Enter text :"))

# vowels=0
# for i in range(0,len(text)):
#     if text[i]=='a' or text[i]=='e' or text[i]=='i' or text[i]=='o' or text[i]=='u' :
#         vowels=vowels+1
# print(vowels)

# Pattern :

for i in range(0,4):
    for j in range(0,4-i):
        print(" ")
    for k in range(0,i+1):
        print("*")
    for l in range(0,4-i):
        print(" ")
    
    
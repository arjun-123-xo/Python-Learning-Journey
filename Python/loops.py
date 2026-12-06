'''# for loop 
i=1
for i in range(1,4):       # range(start,end)  start from 1 and end before 4
    print("Hii")

# while loop 
j1=1
while j1<7:
    print("I")
    j1+=1

# create a table 5
i1=5
j=1
while j<=10:
 print(i1,"*",j,"=",i1*j) 
 j+=1


# using for loop 
num=int(input("Enter the number :"))
j=1
for j in range(1,11):
   print(num,"*",j,"=",num*j)
   j+=1

'''
'''
  Q. Write a program that asks the user to enter 5 numbers.

Your program should:

Use a for loop.
Take 5 numbers from the user.
Count how many numbers are even.
Count how many numbers are odd.
Print the final counts.

'''
'''
even = 0
odd = 0

for i in range(5):
    num = int(input("Enter number: "))

    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)
'''

# Q. Write suare or each number from 1 to 10
i=1
while i<=10:
 print(i*i)
 i+=1

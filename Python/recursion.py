
# Hindi: Jab koi function apne aap ko call karta hai, use recursion kehte hain.

# This function runs only once because it doesn't call itself.
def hello():
    print("Hello")

hello()




def facto(n):
    if n==0 or n==1:
        return 1
    return n*facto(n-1)
result=facto(3)
print(result)


# Q. Print numbers from 10 to 1.

def num(n):
    for i in range(n,0,-1):
        print(i)

num(10)


# Find the sum of numbers from 1 to n using recursion.

def sum_numbers(n):
    total=0
    for i in range(1,n+1):
        total=total+i
    print(total)

sum_numbers(5)




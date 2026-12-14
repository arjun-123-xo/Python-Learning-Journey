# (try,   except,  finally )

# n exception is an error that occurs while a Python program is running.
# ex
'''
a=10
b=0
print(a/b)
'''
# to resolve this

try:
    num = int(input("Enter number: "))
    print(100 / num)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Please enter a valid number!")


# 3.else block
# The else block executes only when no exception occurs.

try:
    a,b=map(int,input("enter any two number").split())
    result=a/b
except ZeroDivisionError:
    print("Cannot divide by Zero")

else:
    print('Result',result)

    # finally block

    # The finally block always executes, whether an exception occurs or not.

try:
    print(10 / 2)

except ZeroDivisionError:
    print("Error occurred")

finally:
    print("Program completed")


    # Ex :

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Enter numbers only")

else:
    print("Answer:", result)

finally:
    print("Thank you!")


'''
Coding Assignment
Create a Calculator using Exception Handling.

Requirements:
1. Take two numbers from the user.
2. Ask for an operator (+, -, *, /).
3. Handle division by zero.
4. Handle invalid numeric input.
5. Use else and finally.
'''


try:
    a, b = map(float, input("Enter any two numbers: ").split())

    symbol= input("Which operation (+, -, *, /): ")

    if symbol == "+":
        result = a + b

    elif symbol == "-":
        result = a - b

    elif symbol == "*":
        result = a * b

    elif symbol == "/":
        result = a / b

    else:
        raise ValueError("Invalid operator!")

except ValueError as e:
    print("Error:", e)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

else:
    print("Result:", result)

finally:
    print("Calculator execution completed.")

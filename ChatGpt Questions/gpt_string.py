# Q.1 Take a name as input and print it in uppercase.
name=str(input("Enter your name :"))
print(name.upper())

# Q.2 Reverse "Python" using slicing.
text="Python"
print(text[::-1])

# Q.3 Count how many times "a" appears in "banana".
text="banana"
number=text.count("a")
print(number)

# Q.4 Remove extra spaces from "   Hello Python   "

name="   Hello Python   "
print(name.strip())

# Q.5 Convert "Python,Java,C++" into a list using split()

A="Python,Java,C++"
print(A.split(","))

word = "hello"

new_word = word.replace("h", "y")

print(word)
print(new_word)    # because Orignal string can't be change

word = "apple"
print(word.replace("p", "b"))   # only replace one (or) first p apperence





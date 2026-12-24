# What is List Comprehension?

'''
List Comprehension का मतलब है कम code में नई list बनाना।
'''

'''
Syntax :: new_list = [expression for item in iterable]
'''

num=[1,2,3,4,5]

squares=[]
for i in num:
    squares.append(i**2)
print(squares)

'''
# List Comprehension  method:

numbers = [1, 2, 3, 4, 5]

squares = [i**2 for i in numbers]

print(squares)
'''

# iterable ::	Existing list, tuple, range, etc.

'''
List Comprehension with if condition
'''
# Traditional method:

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)

print(even)

############################## List Comprehension method ::  #########################

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even = [i for i in numbers if i % 2 == 0]

print(even)

# syntax
'''
new_list = [expression_if_true if condition else expression_if_false for item in iterable]
'''


# 5. Working with Strings ::
names = ["arjun", "rahul", "amit"]

result = [i.upper() for i in names]

print(result)



word = "machinelearning"

vowels = [i for i in word if i in "aeiou"]

print(vowels)

'''
Nested List Comprehension
'''
result = [(i, j) for i in range(1, 3) for j in range(1, 3)]

print(result)

'''
result = []

for i in range(1, 3):
    for j in range(1, 3):
        result.append((i, j))
'''


############################   2. Set Comprehension {}  #######################

# Definition: Set comprehension creates a new set using an iterable.
#              It automatically removes duplicate values.


'''
Syntax :: new_set = {expression for item in iterable}
'''
numbers = [1, 2, 2, 3, 3, 4]

unique = {x for x in numbers}

print(unique)

# 2) 2: With condition

numbers = [1, 2, 3, 4, 5, 6]

even = {x for x in numbers if x % 2 == 0}

print(even)

''' {2, 4, 6} '''


############################   3. Dictionary Comprehension {key: value}  ###############

''' Syntax :: new_dict = {key: value for item in iterable}
'''

numbers = [1, 2, 3, 4, 5]

squares = {x: x**2 for x in numbers}

print(squares)


# a) 2: With condition

numbers = [1, 2, 3, 4, 5, 6]

even = {x: x**2 for x in numbers if x % 2 == 0}

print(even)


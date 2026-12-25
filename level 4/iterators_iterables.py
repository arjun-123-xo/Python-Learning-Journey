# What is an Iterable?
'''
An Iterable is any Python object that allows you to 
access its elements one by one.

iterable ::

Examples:
- List
- Tuple
- String
- Set
- Dictionary
- Range

'''
numbers = [10, 20, 30, 40]

for i in numbers:
    print(i)

'''
Here, numbers is an iterable because we can loop through it.
'''

# 2)What is an Iterator?

# An Iterator is an object that remembers its current 
# position and gives you the next element whenever you request it.


'''
Function	      Purpose
iter()	      Converts an iterable into an iterator
next()	      Returns the next element from an iterator
'''


numbers = [11, 22, 33, 40,90]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))



'''
Difference between Iterable and Iterator ::

Iterable	                                     Iterator
Can be looped over                	       Produces elements one by one

Example: List	                           Example: iter(list)

Does not necessarily remember
iteration position	                       Remembers current position

Can create an iterator using iter()	       Uses next() to get elements

'''
# Iterator
# Remembers the current position


'''
What happens when elements finish? ::
    numbers = [10, 20]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))

Output ::

10
20
StopIteration

To avoid this error, we can use try-except:
'''
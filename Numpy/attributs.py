# 1. What is ndim?
# 2. What is shape?
# 3. What is size?

import numpy as np
'''
2D Array
10  20  30

40  50  60
'''


'''Concept 1
:::::::      .ndim - Number of Dimensions

a1=np.array([[1,2],[3,4]])
print(a1.ndim)
|
------------------------------> 2

Because the array has two dimensions: rows and columns.
- 1D = One dimension
- 2D = Two dimensions
- 3D = Three dimensions
'''


'''
Concept 2
            shape – (Rows , Columns)

shape tells us the size of each dimension


print(arr.shape)
|
--------------------> (2, 3)
'''


'''
    Concept 3:::
                size – Total Elements

print(arr.size)
|------------------> 6


Because : 10, 20, 30, 40, 50, 60

size=number of row * number of colum

EX:
2D Array
10  20  30

40  50  60
'''

# Difference b/w them :
'''  Attribute	         Meaning	           Output
    1)   ndim	   Number of dimensions	           2
    2)   shape         Rows and columns	         (2, 3)
    3)   size	      Total elements           	   6
'''


##########      dtype         ###########
''' dtype tells us the data type of elements stored in an array.
'''
a1=np.array([1,2,3])
print(a1.dtype)

arr = np.array([10.5, 20.5, 30.5])

print(arr.dtype)


# EX:
a2=np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

a=np.array(["Arjun",2,3])
print(a2.ndim)
print(a2.size)
print(a2.shape)
print(a2.dtype)

print(a.dtype)



# Create python virtual environment 

#    python -m venv .venv   = It create virtual environment 

# .\.venv\Scripts\Activate.ps1  = It activate environment 


import numpy as np

# Create one array
a1=np.array([10, 20, 30, 40, 50])

# Printing array
print("Array :",a1)

# # Multiplication
print("Multiplication with 2 :",a1*2)

# Sum
print("Total sum of array :",np.sum(a1))

print("Total sum of array :",np.sum(a1*2))

'''
#######   Coding Assignment   ############

# Create an array [75, 85, 90, 65, 95]

Perform these operations:
1. Print the complete array.
2. Add 5 marks to every student.
3. Multiply every mark by 2.
4. Calculate the total marks.
5. Calculate the average marks.'''

import numpy as np

a2=np.array([75, 85, 90, 65, 95])

print(a2)

print("Adding 5 marks to every student :",a2+5)

print("Multiply by 2 to every student :",a2*2)

total=sum(a2)
print("Total marks :",np.sum(a2))

print("Average :",total/len(a2))



# Array Creation


'''
# 1) NUMPY = create 1D, 2D , 3D array

1 D array =np.array([1,2,3])

2D array =np.array([[1,2,3],[4,5,6]])

3D array =np.array([[[1,2,3],[4,5,6]],
                    [[3,2,4],[7,5,8]]])

'''

'''
# 2. np.zeros()

SYNTAX :  np.zeros(shape)


Here shape mean's : (any single digit )=That mean's it's 1D array)

Example : a1=np.array([1,2,34])


IF : (x,y) = It mean's it's 2D array

Example : a2=np.array([[1,2,3],
                        [4,2,3]])

'''


'''
### 3. np.ones()

Definition ::: np.ones() creates an array filled with ones.


Syntax ::  np.ones(shape)


1D = np.ones(3)
print(1D)
   |
   |
   --->Output : [1 1 1]

2D =np.ones(3,2)

[[1 1]
 [1 1]
 [1 1]]

'''

'''
# 4.np.arange()

Definition::: np.arange() creates an array containing evenly spaced values within a given range.

Syntax: np.arange(start, stop, step)

&*^%&#&$*   == Remember: The (((stop))) value is excluded.


Example :
1) arr = np.arange(1, 10)

print(arr) --------- ---------> [1 2 3 4 5 6 7 8 9]



2) arr = np.arange(2, 20, 2)

print(arr)  -------- - ------> [ 2  4  6  8 10 12 14 16 18]


'''


''' 5)  np.linspace()

'''



####   Combined concept Example 


a = np.zeros(4)
b = np.ones(5)
c = np.arange(5, 25, 5)
d = np.linspace(0, 100, 6)

print("Zeros:", a)
print("Ones:", b)
print("Arange:", c)
print("Linspace:", d)


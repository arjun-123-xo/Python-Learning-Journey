# In simple words: NumPy automatically adjusts how arrays 
# work together during calculations.

import numpy as np


###################     1. Broadcasting with a scalar   #############

a = np.array([10, 20, 30])

print(a + 5)
print(a * 2)

'''
[15 25 35]
[20 40 60]
'''


#####################    2. Broadcasting with 1D and 2D arrays  ##############3

a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b = np.array([1, 2, 3])

print(a + b)

'''
[[11 22 33]
[41 52 63]]
'''

'''
How does it work?

NumPy adds b to each row of a.

Two dimensions are compatible if:
1. They are equal, OR
2. One of them is 1.

Example:
Shape A	   Shape B	    Compatible?
(2, 3)	    (3,)	    Yes
(2, 3)	   (2, 1)	    Yes
(2, 3)	    (2,)	   [ No ]
(3, 3)	   (3, 3)	    Yes


NumPy compares dimensions from right to left:

ex :a = (2, 3)
    b = (2,)
        ↑
        3 != 2

'''

'''
4. Real-world AI/ML application
Suppose you have a dataset containing student marks in three subjects
and want to add bonus marks to each subject.
'''

marks=np.array([20,13,11],
                [17,18,10])

extra=np.array([0,2,5])

print(marks+extra)

#[[75 82 93]
#[65 77 88]]




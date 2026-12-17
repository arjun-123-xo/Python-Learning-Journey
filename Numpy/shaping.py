'''
We'll learn:
1. reshape() – Change array dimensions.
2. flatten() – Convert a multidimensional array into 1D.
3. ravel() – Flatten an array with a view when possible.
4. transpose() – Convert rows into columns and columns into rows.
5. resize() – Change array shape and potentially its size.
'''

import numpy as np


# Topic 1: reshape()



a = np.array([1, 2, 3, 4, 5, 6])

b = a.reshape(2, 3)

print(b)


'''
OutPut :: [[1 2 3]
            [4 5 6]]
'''

a = np.arange(1, 13)

print(a.reshape(3, 4))
print(a.reshape(4, 3))
print(a.reshape(2, 6))
print(a.reshape(2, 2, 3))

'''
Using -1 in reshape
NumPy can automatically calculate one dimension for you.
'''
a = np.arange(1, 13)

print(a.reshape(3, -1))


''' flatten() and ravel() '''
# Both functions convert a multidimensional NumPy array into a one-dimensional array.

# flatten()  :: It converts a 2D or multidimensional array into a 1D array.

# ravel()  :: ravel() also converts a multidimensional array into a 1D array.


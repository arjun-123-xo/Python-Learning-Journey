# NumPy Data Types and Type Conversion
import numpy as np

''' astype() to convert an array from one data type to another.

Syntax ::
        array.astype(new_data_type)
'''
a = np.array([10, 20, 30])

b = a.astype(float)

print(b)
print(b.dtype)

'''
[10. 20. 30.]
float64
'''

# float to integer ::  b = a.astype(int)

''' Decimal portions are removed, not rounded. '''

######################   Integer to String  ###############

a = np.array([10, 20, 30])

b = a.astype(str)

print(b)
print(b.dtype)



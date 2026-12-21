# np.split() – Splitting arrays

import numpy as np

'''
Syntax:  np.split(array, number_of_parts)
'''

a=np.array([4,3,2,1])

result=np.split(a,2)
print(result)

''' Important: With np.split(), the array must be evenly divisible 
by the number of parts.  '''





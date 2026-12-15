'''Index	0	1	2	3	4	5
   Value	5	10	15	20	25	30

   Negative indexing:
   Index	-6	-5	-4	-3	-2	-1
   Value	5	10	15	20	25	30
'''
import numpy as np
b = np.array([100, 200, 300, 400, 500])

print(b[0])
print(b[-1])
print(b[2])


# umPy Slicing :::  Slicing means extracting multiple elements from an array.
'''
# array[start:stop:step]

- start: Starting index (included).
- stop: Ending index (excluded).
- step: How many positions to skip.

'''

a = np.array([10, 20, 30, 40, 50, 60])

print(a[1:4])  # [20 30 40]
print(a[:3])   # [10 20 30]
print(a[2:])   # [30 40 50 60]   Note :: not give any end point so go upto end
print(a[::2])  # [10 30 50]



'''
2D NumPy Indexing ::

TO access : array[row, column]

############### Note :: Indexing start with 0 in both row and column

'''
a2=np.array([
            [1,2,3],
            [8,6,4],
            [3,5,6]
])

print(a2[2,2])
print(a2[1,2])
print(a2[1, :])  #### : → Select all columns in that row.
    # |
    # ----> [8,6,4]

print(a2[:, 1])  #----> [2,6,5]

'''
2D Array Slicing :: array[row_start:row_stop, column_start:column_stop]

'''

import numpy as np

a = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(a[0:2, 0:2])

'''
[[10 20]
[40 50]]

Explanation:
- 0:2 selects rows 0 and 1.
- 0:2 selects columns 0 and 1.

after selecting print all that row and column
'''



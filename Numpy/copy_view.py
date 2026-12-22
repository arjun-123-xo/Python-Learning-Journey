import numpy as np

# 1. Copy – copy()
'''A copy creates a completely independent array.
Changes to the original do not affect the copy.
'''

a = np.array([10, 20, 30])

b = a.copy()

a[0] = 100

print("Original:", a)
print("Copy:", b)

'''
Original: [100  20  30]
Copy: [10 20 30]
'''

'''
. View – view()
A view creates another array that shares the same underlying data.
'''

a = np.array([10, 20, 30])

b = a.view()

a[0] = 100

print("Original:", a)
print("View:", b)

'''
Original: [100  20  30]
View: [100  20  30]
'''

'''
Feature	                           Copy	              View
Function	                      copy()	         view()
Shares data?	                    No	              Yes
Original changes affect it?	        No	              Yes
Independent data?	                Yes                No
'''
# BEST EXAMPLE

a = np.array([5, 10, 15])

b = a.copy()
c = a.view()

a[1] = 100

print(b)
print(c)

'''
[5,10,15]
[5 100 15]  See the index
'''



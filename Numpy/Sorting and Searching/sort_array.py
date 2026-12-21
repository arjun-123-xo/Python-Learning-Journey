import numpy as np

# # ascending order by default.

# a=np.array([10,70,50,30,90])

# b=np.sort(a)
# print(b)

# # Descending order:
# print(np.sort(a)[::-1])


# ##########      2. Sorting a 2D array      ###########
# #  Same 


# a = np.array([
#     [30, 10, 20],
#     [60, 40, 50]
# ])

# print(np.sort(a))
# print(np.sort(a)[::-1])


# '''  Sorting each column and Row

# a = np.array([
#     [30, 10, 20],
#     [60, 40, 50]
# ])
# '''

# print(np.sort(a, axis=0))   # Each column is sorted independently
#                             # and it is alredy sorted column-wise
# '''
# Output ::
#     [[30 10 20]
#     [60 40 50]]
# '''

# #  ROw-wise 
# print(np.sort(a,axis=1))  # It sort row's one by one 
# '''
# Output::
#         [[10 20 30]
#         [40 50 60]]
# '''


# '''  np.where() – Find positions based on a condition
# '''

# a = np.array([10, 20, 30, 40, 50])

# result = np.where(a > 25)

# print(result)

# ''' It give index of array
# Output ::
#         (array([2, 3, 4]),)

# If you want output like 
# [30,40,50]

# then you need to write 
# print(a.[np.where(a>20)])
# '''
# print(a[np.where(a>20)])


# #####################    np.argmax() and np.argmin()    ###################

# # These return the index of the maximum and minimum values.

# a = np.array([10, 50, 20, 90, 30])

# print(np.argmax(a))  # 3
# print(np.argmin(a))  # 0


# # For a 2D array, you can specify an axis:

# a = np.array([
#     [10, 90, 30],
#     [50, 20, 80]
# ])

# # If 0 then see column wise , and if 1 then see Row-wise

# '''
# - axis=0: Maximum index within each column.
# - axis=1: Maximum index within each row.
# '''

# print(np.argmax(a, axis=0))  # [1 0 1]
# print(np.argmax(a, axis=1))  # [1 2]


###############################     NumPy Filtering      #################

# use condition in this bracket = []

a=np.array([1,2,3,4,5,6,9])

print(a[a>2])
print(a[a%2==0])

print(a[(a>4 ) & (a<6)])
print(a[(a>4 ) | (a<6)])   # | (or)  \| → OR operator  Output = [1 2 3 4 5 6 9]


'''
Operator	Meaning
    &	      AND
    \|	      OR
    ~	      NOT
    ==	      Equal
    !=	      Not equal
'''


##############################      NumPy np.unique()    ##################

'''  np.unique() returns only the unique (non-repeated)
        elements from an array, in sorted order.

Syntax:
        np.unique(array)

'''
marks = np.array([80, 90, 80, 70, 90, 60, 70])

result = np.unique(marks)

print(result)    # [60 70 80 90]

values, counts = np.unique(marks, return_counts=True)  # count = Frequency of each element

'''
- np.unique(marks) → Finds all unique (non-repeated) values.
- return_counts=True → Counts how many times each unique value appears.
'''


print(values)
print(counts)

'''
Output ::
        [60 70 80 90]
        [1 2 2 2]

Explaination ::
- 60 appears once.
- 70 appears twice.
- 80 appears twice.
- 90 appears twice.
        '''






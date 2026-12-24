# 1. np.sum() – Calculate total
import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(np.sum(a))

#  2. np.mean() – Calculate average

print(np.mean(a))

'''
        sum of value
Mean =-----------------
        Number of values

'''

# 3. np.max() – Find maximum value

print(np.max(a))
# ----------------> 50

# 4. np.min() – Find minimum value
print(np.min(a))


# 5. np.std() – Standard deviation
'''Standard deviation measures how spread out the values are around their mean.'''

print(np.std(a))

# 6. np.argmax() and np.argmin()

'''These return the index of the maximum and minimum values.'''

print(np.argmax(a))  # 4
print(np.argmin(a))  # 0


'''
Aggregate functions on 2D arrays
'''
marks = np.array([
        [70, 80, 90],
        [40, 50, 60],
        [85, 95, 75]
])

print(np.sum(marks))
print(np.mean(marks))
print(np.max(marks))
print(np.min(marks))


########  8. Important concept: axis  ###########

# important for AI/ML.
'''
- axis=0: Perform operation column-wise (down the rows).
- axis=1: Perform operation row-wise (across the columns).

Example ::
marks = np.array([
        [70, 80, 90],
        [40, 50, 60],
        [85, 95, 75]
])

'''

print(np.sum(marks, axis=0))
#                ----------------> [195 225 225]

print(np.sum(marks, axis=1))
        #     ------------------> [240 150 255]


print(np.mean(marks,axis=1))
print(np.max(marks,axis=1))
print(np.min(marks,axis=1))

print(np.mean(marks,axis=0))
print(np.max(marks,axis=0))
print(np.min(marks,axis=0))



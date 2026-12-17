'''
Coding Assignment

Perform these five tasks:
1. Create an array of 10 zeros using np.zeros().
2. Create a 3 × 3 array of ones using np.ones().
3. Generate even numbers from 2 to 20 using np.arange().
4. Generate 10 equally spaced values between 0 and 50 using np.linspace().
5. Create a 2 × 4 array of zeros containing integers.
'''

import numpy as np

a1=np.zeros(10)
print(a1)

a2=np.ones([3,3]) #  ------> ((3,3))
print(a2)

a3=np.arange(2,21)
for i in a3:
    if i%2==0:
        print("Even number from 2 to 20 :", i)

# (or)

a3 = np.arange(2, 21, 2)

print(a3)




a4=np.linspace(0,50,10)

print(a4)


# Create a 2 × 4 array of zeros containing integers

a6=np.zeros((2,4),dtype=int)

print(a6)


'''
write a Python program that creates a 3 × 3 NumPy
array and prints its ndim, shape, size, and dtype.
'''

a=np.array([
            [1,2,3],
            [4,6.9,3],
            [2,5,8]  ])   #= If I enter of the value in decimal then 
                            # output of dtype is [float64] otherwise [int64]

print(a.ndim)
print(a.size)
print(a.shape)
print(a.dtype)



## Slicing and Indexing in array::

'''
Create a 4×4 NumPy array:
Perform these operations:
1. Print the element 70.
2. Print the entire third row.
3. Print the entire second column.
4. Extract this subarray: [[60 70]
                            [100 110]]
5. Extract the last two rows.
'''

arr=np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
])

print(arr[1,2])
print(arr[2,:])
print(arr[:,1])

print(arr[1:3,1:3])

print(arr[2:4,0:4])


# Practice assignment
'''
Predict the outputs:
1. np.sum(data)
2. np.mean(data)
3. np.max(data)
4. np.min(data)
5. np.sum(data, axis=0)
6. np.sum(data, axis=1)
'''

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(np.sum(data))
print(np.min(data))
print(np.mean(data))

print(np.sum(min,axis=1))




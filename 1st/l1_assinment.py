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
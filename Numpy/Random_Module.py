import numpy as np

###########################   1. np.random.randint()  ########################

a = np.random.randint(1, 10, size=5)

print(a)

# Output may be difference

'''
- 1 = minimum (included)
- 10 = maximum (excluded)
- size=5 = generate five numbers

'''

###########################   2. np.random.rand()     ###################

# Generates random decimal values between 0 and 1.

a = np.random.rand(3)
print(np.random.rand(2, 3))
print(a)

'''print(np.random.rand(2, 3)) :: It will give randum number from 0 to 1
                                    but in (2,3) array form

Negative and positive values are both possible.
                                    
[[0.23847623 0.55676565 0.9956684 ]
[0.15532221 0.86362238 0.30325696]]
'''

''' [0.23 0.75 0.41] may be differ '''

#####################    3. np.random.randn()   #############

# Generates random values from a standard normal distribution.

a = np.random.randn(5)
print(a)


'''  Values can be positive or negative. '''


########################   4. np.random.seed()  ################

np.random.seed(42)

print(np.random.randint(1, 10, size=5))
print(np.random.randint(1, 10, size=5))

'''
Each time you run this complete code,
you get the same sequence of results.
'''



'''
Function	                           Purpose
np.random.randint()	------>     Random integers
np.random.rand()	------>     Random decimals between 0 and 1
np.random.randn()	------>     Standard normal distribution
np.random.seed()	------>     Reproducible random sequence
np.random.choice()	------>     Randomly select elements
'''



##################    random choice  ################

a = np.array([10, 20, 30, 10, 30])

print(np.random.choice(a, size=3))

'''
[20 50 10] may change
It randomly selects 3 elements from the array.

Important: Yes, the same number can appear twice by default 
because replace=True is the default.
'''

# This selects 2 elements without repetition.

random=np.random.choice(a, size=2, replace=False)

print(random)

'''
[20 30 30]
[20 10]
'''




'''
Join two arrays:
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
'''
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

result=np.concatenate((a,b))

print(result)

'''
join these 2D arrays horizontally using axis=1:
'''
a = np.array([[1, 2],
            [3, 4]])

b = np.array([[5, 6],
            [7, 8]])

output=np.concatenate((a,b),axis=1)
print(output)

'''
Split this array into 3 equal parts:

        a = np.array([10, 20, 30, 40, 50, 60])
'''

a = np.array([10, 20, 30, 40, 50, 60])
Output=np.split(a,3)
print(Output)



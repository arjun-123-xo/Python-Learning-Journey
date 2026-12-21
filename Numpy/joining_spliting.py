import numpy as np

# # NumPy Joining and Splitting Arrays

# '''
# syntax :  np.concatenate((array_1,array_2))
# '''

# a=np.array([1,2,3])
# b=np.array([6,5,9])

# result=np.concatenate((a,b))
# print(result)


########################### Joining 2D arrays using axis ####################

a = np.array([[1, 2],
            [3, 4]])

b = np.array([[5, 6],
            [7, 8]])

# result_1=np.concatenate((a,b),axis=0)
# result_2=np.concatenate((a,b),axis=1)

# print(result_1)
# print(result_2)


############################    3. np.vstack() and np.hstack()    #######################

'''
Function	                 Meaning
np.vstack()  ----->	   Stack arrays vertically
np.hstack()	 ----->    Stack arrays horizontally
'''
print(np.vstack((a, b)))
print(np.hstack((a, b)))

# same result in upper case




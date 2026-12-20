import numpy as np

# # 1) reshape()

# a = np.array([1, 2, 3, 4, 5, 6])

# b = a.reshape(6,1)

# print(b)

# # Remember :: reshape can be [(3,2),(2,3),]

# # 2D

# a1=np.array([[1,2,3],
#             [3,4,2]])

# print(a1.reshape(6,1))

# # Remember :: reshape can be [(3,2),(2,3),]

# # 2D

# a1=np.array([[1,2,3],
#             [3,4,2]])

# print(a1.reshape(6,1))
# print(a1.reshape(-1, 3))
# print(a1.reshape(3,-1))       # if we take one of the row or column as -1 then python
#                                 # Automaticaly take the value of second one to make sure  ( n*m )


'''  flatten()  '''

a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b=a.flatten()
b[0]=200

print( a.flatten())

print(b)

print(a)
# print(b)


'''   ravel()   '''

c=a.ravel()
c[0] = 100

print(c)
print(a)


# Transpose = .T

arr=np.array([["a","b","c"],
            ["d","e","f"]])

b=np.transpose(arr)            # Note : Shape become (2,3) ---> (3,2)

print("Before Transpose :",arr)
print("After Transpose :",b)

'''
    Two ways to transpose
    1) b=np.transpose(array)
    2) b=array.T
'''

''' Best Example to understand '''

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.T)
print(a.T.shape)


########      resize() ans reshape()  in NumPy   ##########





import numpy as np

# 1) reshape()

a = np.array([1, 2, 3, 4, 5, 6])

b = a.reshape(6,1)

print(b)

# Remember :: reshape can be [(3,2),(2,3),]

# 2D 

a1=np.array([1,2,3],
            [3,4,2])

print(a1.reshape(6,1))

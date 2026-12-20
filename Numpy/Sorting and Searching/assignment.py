import numpy as np

# Sorting of array

a = np.array([
    [40, 10, 30],
    [20, 60, 50],
    [70, 90, 80]
])

print(np.sort(a, axis=1))
print(np.sort(a, axis=0))
print(np.where(a > 50))
print(np.argmax(a, axis=1))

print(a[np.where(a>40)])   # Form 1D array



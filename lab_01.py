import numpy as np

a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
print(a)

# get a specific row
print(a[0, :])

# get a specific column
print(a[:, 0])

# get between two index
print(a[0, 2:5])

# modify array
a[1, 6] = 166
print(a)

a[0, :]= 5
print(a)

a[0, :]= [1, 3, 5, 7, 9, 11, 13]
print(a)

# 3-D array
a = np.array([[[1,2, 3], [4,5,6]], [[7,8, 9], [10,11,12]]])
print(a)

# 0s matrix

np.zeros
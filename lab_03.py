import numpy as np

mat = np.ones((5, 5))
print(mat)

z = np.zeros((3,3))
z[1,1] = 9
print(z)

mat[1:4, 1:4] = z
print(mat)


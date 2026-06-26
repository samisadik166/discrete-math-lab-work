import numpy as np

a = np.array([1,2,3])
print(a)

b = np.array([[1,2,3], [4,5,6]])
print(b)

#get dimension
print(b.ndim)

#get shape
print(b.shape)

#get data type
print(b.dtype)

#get byte
print(b.nbytes)

#get itemsize
print(b.itemsize)

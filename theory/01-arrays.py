# arrays and creating them
import numpy as np

a = np.array([1, 2, 3, 4])
print(a)

b = np.array([[1, 2], [3, 4]])
print(b)

print(np.zeros(3))
print(np.ones((2, 3)))
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
print(np.full((2, 2), 7))
print(np.eye(3))

# shape, dimensions, data type, size
print(a.shape)
print(b.shape)
print(b.ndim)
print(a.dtype)
print(a.size)


# Sample output:
# [1 2 3 4]
# [[1 2]
#  [3 4]]
# [0. 0. 0.]
# [[1. 1. 1.]
#  [1. 1. 1.]]
# [0 2 4 6 8]
# [0.   0.25 0.5  0.75 1.  ]
# [[7 7]
#  [7 7]]
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]
# (4,)
# (2, 2)
# 2
# int64
# 4

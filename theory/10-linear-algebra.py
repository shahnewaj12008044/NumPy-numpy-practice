# linear algebra
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(np.dot(a, b))  # matrix multiplication
print(a @ b)         # same thing, shorter

print(a.T)  # transpose

print(np.linalg.det(a))  # determinant
print(np.linalg.inv(a))  # inverse

# solve a x = b for x, where a is a matrix
c = np.array([[2, 1], [1, 3]])
d = np.array([5, 10])
print(np.linalg.solve(c, d))

print(np.linalg.norm(a))  # length of the matrix as a vector


# Sample output:
# [[19 22]
#  [43 50]]
# [[19 22]
#  [43 50]]
# [[1 3]
#  [2 4]]
# -2.0000000000000004
# [[-2.   1. ]
#  [ 1.5 -0.5]]
# [1. 3.]
# 5.477225575051661

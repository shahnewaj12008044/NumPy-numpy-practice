# problem: solve these two equations
#   2x + 3y = 13
#   5x - y = 7
# then check the answer by putting x and y back in
import numpy as np

a = np.array([[2, 3], [5, -1]])
b = np.array([13, 7])

x, y = np.linalg.solve(a, b)
print(x, y)

# check
print(2 * x + 3 * y)
print(5 * x - y)

# a 3x3 system: x + y + z = 6, 2x - y + z = 3, x + 2y - z = 2
c = np.array([[1, 1, 1], [2, -1, 1], [1, 2, -1]])
d = np.array([6, 3, 2])
print(np.linalg.solve(c, d))


# Sample output:
# 2.0 3.0
# 13.0
# 7.0
# [1. 2. 3.]

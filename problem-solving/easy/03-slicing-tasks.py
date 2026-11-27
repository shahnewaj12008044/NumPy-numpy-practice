# problem: from the array below, get
# a) the first 3 elements, b) the last 2, c) the middle three, d) every other element
import numpy as np

a = np.array([5, 10, 15, 20, 25, 30, 35, 40])

print(a[:3])
print(a[-2:])
print(a[3:6])
print(a[::2])

# same idea on a 3x3 matrix: the middle row and the last column
m = np.arange(1, 10).reshape(3, 3)
print(m[1])
print(m[:, 2])


# Sample output:
# [ 5 10 15]
# [35 40]
# [20 25 30]
# [ 5 15 25 35]
# [4 5 6]
# [3 6 9]
